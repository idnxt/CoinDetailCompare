"""FastAPI application: local HTTP API for the C# desktop app."""
from __future__ import annotations

import json
import queue
import subprocess
import threading
import time
from pathlib import Path

import numpy as np
from fastapi import FastAPI, HTTPException, Response

from . import __version__
from .config import Config
from .contracts import (
    AnomalyRequest,
    AnomalyResponse,
    CompareRequest,
    CompareResponse,
    EmbedRequest,
    EmbedResponse,
    EmbedSideResult,
    NumistaSearchRequest,
    NumistaSearchResponse,
    PreprocessRequest,
    PreprocessResponse,
    SearchRequest,
    SearchResponse,
    Side,
    VectorPoint,
    VectorProjectRequest,
    VectorProjectResponse,
    VectorRegenRequest,
    VectorRegenResponse,
)
from .numista import NumistaClient, parse_manual_numista_link
from .preprocess import preprocess
from .search import SearchEngine
from .storage import Storage

# --- singletons (built once at import; heavy deps load lazily) ---
CONFIG = Config.load()
STORAGE = Storage(CONFIG)
SEARCH = SearchEngine(CONFIG, STORAGE)
NUMISTA = NumistaClient(CONFIG)

# Serializes endpoint-level work (FAISS reads/writes + DB + worker calls) so
# two concurrent requests can never interleave index mutations. Single-user
# app: the cost of serialization is negligible compared to the inference.
_GPU_LOCK = threading.Lock()

# GPU idle policy: the worker process stays warm for _GPU_IDLE_SECONDS after
# the last GPU request (back-to-back requests skip the model reload), then it
# EXITS and the OS reclaims 100% of its RAM and VRAM -- the CUDA context
# (~0.3-0.5 GB) and the ~5 GB CPU-side model load included, neither of which
# torch can give back in-process. This process therefore never imports torch
# at all: an idle backend holds a few hundred MB and zero VRAM.
_GPU_IDLE_SECONDS = 60.0

# A worker request must answer well within the C# client's 300 s HTTP
# timeout; 280 s leaves headroom for the response to travel back.
_WORKER_TIMEOUT = 280.0


class _WorkerGone(RuntimeError):
    """The GPU worker could not serve a request (crash / idle-exit race /
    timeout / broken pipe), even after the automatic respawn+retry."""


class _WorkerClient:
    """Owns the short-lived GPU worker process (coinbackend.gpuworker).

    JSON line protocol over stdio: one request {"id", "action", "payload"}
    per line in, one response {"id", "result"|"error"} per line out. The
    worker exits by itself 60 s after its last request; a request that hits
    a dying worker (EOF / timeout) is retried once on a fresh worker --
    embed/anomaly are pure computations, so a retry is always safe.
    """

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._proc: subprocess.Popen | None = None
        self._lines: queue.Queue = queue.Queue()
        self._dead = threading.Event()
        self._next_id = 0
        self.last_request = 0.0  # time.monotonic() of the last worker request

    # -- process management --
    def _ensure(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            return
        self._start()

    def _start(self) -> None:
        import sys

        root = Path(__file__).resolve().parents[1]  # .../CoinDetailCompare.Backend
        self._proc = subprocess.Popen(
            [sys.executable, "-m", "coinbackend.gpuworker"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=None,  # worker diagnostics land on the backend console
            cwd=str(root),
            text=True,
            encoding="utf-8",
        )
        # Per-generation queue + dead flag: a lingering reader thread of a
        # killed worker can then never pollute the new generation's stream.
        lines: queue.Queue = queue.Queue()
        dead = threading.Event()
        self._lines = lines
        self._dead = dead
        threading.Thread(target=self._read_loop, args=(lines, dead, self._proc), daemon=True).start()

    def _read_loop(self, lines: queue.Queue, dead: threading.Event, proc) -> None:
        try:
            for line in proc.stdout:
                lines.put(line)
        except Exception:
            pass
        finally:
            dead.set()
            lines.put(None)  # wake any waiter

    def _kill(self) -> None:
        proc, self._proc = self._proc, None
        if proc is not None and proc.poll() is None:
            try:
                proc.kill()
            except Exception:
                pass

    def shutdown(self) -> None:
        with self._lock:
            self._kill()

    def proc_alive(self) -> bool:
        with self._lock:
            return self._proc is not None and self._proc.poll() is None

    def pid(self) -> int | None:
        with self._lock:
            p = self._proc
            return p.pid if (p is not None and p.poll() is None) else None

    # -- request/response --
    def request(self, action: str, payload: dict, timeout: float = _WORKER_TIMEOUT):
        """Send one request; returns (ok, data).

        ok=True  -> data is the handler's result dict.
        ok=False -> data is the worker's error string (handler-level failure).
        Raises _WorkerGone when the worker could not serve the request at
        all, after one automatic respawn+retry.
        """
        with self._lock:
            last: Exception | None = None
            for _attempt in (1, 2):
                try:
                    return self._attempt(action, payload, timeout)
                except _WorkerGone as exc:
                    last = exc
                    self._kill()  # respawn a fresh worker for the retry
            raise _WorkerGone(f"gpu worker unavailable: {last}") from last

    def _attempt(self, action: str, payload: dict, timeout: float):
        self._ensure()
        if action != "stats":
            # Diagnostics must not look like GPU activity: /debug/vram polls
            # stats, and recording those would reset the idle-age report.
            self.last_request = time.monotonic()
        self._next_id += 1
        rid = self._next_id
        try:
            self._proc.stdin.write(
                json.dumps({"id": rid, "action": action, "payload": payload}) + "\n"
            )
            self._proc.stdin.flush()
        except (OSError, ValueError) as exc:
            raise _WorkerGone(f"worker pipe broken: {exc}") from exc
        deadline = time.monotonic() + timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise _WorkerGone(f"worker timed out after {timeout:.0f}s ({action})")
            try:
                line = self._lines.get(timeout=min(remaining, 0.5))
            except queue.Empty:
                if self._dead.is_set():
                    raise _WorkerGone(f"worker died during {action}")
                continue
            if line is None:
                raise _WorkerGone(f"worker exited during {action}")
            try:
                msg = json.loads(line)
            except (json.JSONDecodeError, TypeError):
                continue  # stray non-JSON line: ignore, keep waiting
            if msg.get("id") != rid:
                continue  # stale line from a previous worker generation
            if "error" in msg:
                return False, msg["error"]
            return True, msg.get("result") or {}


WORKER = _WorkerClient()


def _gpu_embed(path: str) -> np.ndarray:
    """Embed one image file through the GPU worker.

    Also reconciles the FAISS index dim with the model's real dim: the
    indexes were sized from the config default, so when the probed dim
    differs they are rebuilt from the .npy vectors on disk (vectors of the
    old dim are skipped and can be re-embedded via /vector/regenerate).
    """
    ok, data = WORKER.request("embed_image", {"path": str(path)})
    if not ok:
        raise HTTPException(status_code=502, detail=f"gpu worker: {data}")
    vec = np.asarray(data.get("vector") or [], dtype="float32")
    dim = int(data.get("dim") or vec.shape[0])
    if dim and dim != SEARCH.obverse.dim:
        CONFIG.embedding_dim = dim
        SEARCH.rebuild_from_disk()
    return vec


def create_app() -> FastAPI:
    app = FastAPI(title="CoinDetailCompare Backend", version=__version__)

    @app.get("/health")
    def health():
        # This process never imports torch: the reported device is the
        # configured intent. The GPU worker verifies CUDA per request and
        # falls back to CPU when the GPU is unavailable, so the answer is
        # always serviceable. /health must stay cheap (polled every 3 s):
        # it never spawns the worker.
        device = "cuda" if CONFIG.device == "gpu" else "cpu"
        return {
            "status": "ok",
            "version": __version__,
            "device": device,
            "model": CONFIG.model,
            "embedding_dim": CONFIG.embedding_dim,
            "embedder": f"{CONFIG.model} (gpu-worker)",
            "coimg_dir": str(CONFIG.coimg_dir),
        }

    @app.post("/preprocess", response_model=PreprocessResponse)
    def preprocess_endpoint(req: PreprocessRequest):
        try:
            res = preprocess(
                raw_path=req.raw_path,
                side=req.side,
                target_size=req.target_size,
                min_size=CONFIG.min_size,
                background_color=CONFIG.background_color,
                orientation_deg=req.orientation_deg,
                etalon_path=req.etalon_path,
            )
            img = res.pop("image")
            out_path = STORAGE.tmp_path(f"crop_{req.side}_{int(time.time())}.png")
            _write_bgr(out_path, img)
            return PreprocessResponse(
                ok=True,
                crop_path=str(out_path),
                size=res["size"],
                shape_detected=res["shape_detected"],
                orientation_applied_deg=res["orientation_applied_deg"],
            )
        except Exception as exc:
            return PreprocessResponse(ok=False, error=str(exc))

    @app.post("/search", response_model=SearchResponse)
    def search_endpoint(req: SearchRequest):
        with _GPU_LOCK:
            try:
                topk = req.topk or CONFIG.topk
                ob_path = req.obverse_path or (req.crop_path if req.side == "obverse" else None)
                rev_path = req.reverse_path or (req.crop_path if req.side == "reverse" else None)

                if ob_path and rev_path:
                    # Both sides available -> check both permutations (A-A+R-R vs A-R+R-A).
                    ov_vec = _gpu_embed(ob_path)
                    rv_vec = _gpu_embed(rev_path)
                    both = SEARCH.search_both_sides(ov_vec, rv_vec, topk)
                    candidates = [_enrich(c) for c in both]
                    query_side = "both"
                    sides: dict[str, Side] = {}
                    if candidates:
                        sides["obverse"] = Side(coin_id=candidates[0]["coin_id"], pct=candidates[0]["obverse_pct"])
                        sides["reverse"] = Side(coin_id=candidates[0]["coin_id"], pct=candidates[0]["reverse_pct"])
                else:
                    # Single side only -> rank that side.
                    vec = _gpu_embed(req.crop_path)
                    ranked = SEARCH.search_side(req.side, vec, topk)
                    candidates = [_candidate_from_db(cid, s, req.side) for cid, s in ranked]
                    query_side = req.side
                    sides = (
                        {req.side: Side(coin_id=candidates[0]["coin_id"], pct=candidates[0]["overall_pct"])}
                        if candidates
                        else {}
                    )

                return SearchResponse(query_side=query_side, candidates=candidates, sides=sides)
            except HTTPException:
                raise
            except Exception as exc:
                raise HTTPException(status_code=400, detail=str(exc))

    @app.get("/debug/vram")
    def debug_vram():
        """GPU state of the worker process (this process holds no torch at
        all). Reported only when the worker is alive -- /debug/vram never
        spawns it, so polling this endpoint cannot wake the GPU."""
        out = {
            "worker_alive": WORKER.proc_alive(),
            "worker_pid": WORKER.pid(),
            "gpu_idle_seconds": _GPU_IDLE_SECONDS,
            "seconds_since_last_gpu_use": (
                round(time.monotonic() - WORKER.last_request, 1)
                if WORKER.last_request
                else None
            ),
        }
        if out["worker_alive"]:
            try:
                ok, data = WORKER.request("stats", {}, timeout=10.0)
                if ok:
                    out.update(data)
                else:
                    out["worker_error"] = data
            except _WorkerGone as exc:
                out["worker_error"] = str(exc)
        else:
            out["note"] = "worker not running: RAM+VRAM fully released to the OS"
        return out

    @app.get("/references")
    def references(kind: str | None = None):
        """Reference lists (quality, rim, orientation, country) for UI dropdowns."""
        return {"items": STORAGE.list_references(kind)}

    @app.post("/embed", response_model=EmbedResponse)
    def embed_endpoint(req: EmbedRequest):
        """Embed one or both crops and persist {id}_{side}.png + .npy + index entry."""
        with _GPU_LOCK:
            try:
                import shutil

                sides: list[EmbedSideResult] = []
                for side in ("obverse", "reverse"):
                    src = req.obverse_path if side == "obverse" else req.reverse_path
                    if not src:
                        continue
                    img = _read_bgr(src)  # the stored photo is re-encoded from it
                    vec = _gpu_embed(src)
                    photo = STORAGE.photo_path(req.coin_id, side)
                    shutil.copyfile(src, photo)
                    _write_bgr(photo, img)  # re-encode consistent (BGR, no EXIF)
                    vpath = STORAGE.vector_path(req.coin_id, side)
                    np.save(str(vpath), vec.astype("float32"))
                    SEARCH.add_vector(req.coin_id, side, vec)
                    sides.append(
                        EmbedSideResult(
                            side=side,
                            photo_path=str(photo),
                            vector_path=str(vpath),
                            dim=int(vec.shape[0]),
                        )
                    )
                SEARCH.persist()
                return EmbedResponse(ok=True, coin_id=req.coin_id, sides=sides)
            except HTTPException as exc:
                return EmbedResponse(ok=False, coin_id=req.coin_id, error=str(exc.detail))
            except Exception as exc:
                return EmbedResponse(ok=False, coin_id=req.coin_id, error=str(exc))

    @app.post("/anomaly", response_model=AnomalyResponse)
    def anomaly_endpoint(req: AnomalyRequest):
        # Locked even for CPU requests: the shared worker must not run two
        # detections that move the same model between devices at once.
        with _GPU_LOCK:
            try:
                ok, data = WORKER.request("anomaly", req.model_dump())
                if not ok:
                    return AnomalyResponse(
                        is_anomaly=False, score=0.0, heatmap_size=req.heatmap_size, error=data
                    )
                return AnomalyResponse(**data)
            except _WorkerGone as exc:
                return AnomalyResponse(
                    is_anomaly=False, score=0.0, heatmap_size=req.heatmap_size, error=str(exc)
                )

    @app.post("/compare", response_model=CompareResponse)
    def compare_endpoint(req: CompareRequest):
        """Rotation-aligned diff layer (query vs etalon) + 2-D vector projection."""
        from .diffmap import aligned_pair, back_to_query, diff_image, project_2d

        with _GPU_LOCK:
            try:
                query = _read_bgr(req.crop_path)
                etalon_path = STORAGE.photo_path(req.etalon_coin_id, req.side)
                etalon = _read_bgr(str(etalon_path))

                qn, rc, deg, m_q = aligned_pair(query, etalon)
                norm_path, diff_path = None, None
                mean = 0.0
                if req.coin_id is not None:
                    norm_path = STORAGE.normalized_path(req.coin_id, req.side)
                    diff_path = STORAGE.cfg.coimg_dir / f"{req.coin_id}_{req.side}_diff.png"
                    _write_bgr(norm_path, qn)
                    out, mean = diff_image(qn, rc)
                    # Put the layer back in the raw query frame so the UI overlay
                    # covers the whole displayed coin (see back_to_query).
                    hq, wq = query.shape[:2]
                    _write_bgr(diff_path, back_to_query(out, m_q, (wq, hq)))

                # 2-D projection of the search vectors: query + etalon candidates.
                # Visualization only: if it fails (e.g. SVD not converging on a
                # degenerate vector) the diff layer results are still returned.
                points: list[VectorPoint] = []
                try:
                    ids = list(dict.fromkeys([req.etalon_coin_id, *req.candidate_ids]))
                    vectors: list[np.ndarray] = [_gpu_embed(req.crop_path)]
                    labels: list[str] = ["query"]
                    is_query: list[bool] = [True]
                    for cid in ids:
                        vpath = STORAGE.vector_path(cid, req.side)
                        vec = (
                            np.load(str(vpath))
                            if vpath.exists()
                            else _gpu_embed(str(STORAGE.photo_path(cid, req.side)))
                        )
                        vectors.append(vec)
                        labels.append(f"#{cid}")
                        is_query.append(False)
                    pts = project_2d(vectors)
                    points = [
                        VectorPoint(x=round(px, 4), y=round(py, 4), label=lab, is_query=q)
                        for (px, py), lab, q in zip(pts, labels, is_query)
                    ]
                except Exception:
                    points = []

                return CompareResponse(
                    ok=True,
                    normalized_path=str(norm_path) if norm_path else None,
                    diff_path=str(diff_path) if diff_path else None,
                    mean_diff=round(mean, 4),
                    rotation_deg=round(deg, 2),
                    points=points,
                )
            except Exception as exc:
                return CompareResponse(ok=False, mean_diff=0.0, error=str(exc))

    @app.post("/index/rebuild")
    def rebuild_index():
        return SEARCH.rebuild_from_disk()

    @app.post("/vector/project", response_model=VectorProjectResponse)
    def vector_project_endpoint(req: VectorProjectRequest):
        """2-D projection of one coin's own search vector, shown against the
        other coins (explicit ids, or all coins that have a vector for the side)."""
        from .diffmap import project_2d

        with _GPU_LOCK:
            try:
                vectors = [_load_vector(req.coin_id, req.side)]
                labels = [f"#{req.coin_id}"]
                is_query = [True]
                ids = [i for i in dict.fromkeys(req.other_ids) if i != req.coin_id]
                if not ids:
                    # no explicit set: every other coin with a vector for this side
                    ids = [cid for cid, _ in STORAGE.iter_vectors(req.side) if cid != req.coin_id][:49]
                for cid in ids:
                    try:
                        vectors.append(_load_vector(cid, req.side))
                        labels.append(f"#{cid}")
                        is_query.append(False)
                    except Exception:
                        continue  # coin without photo/vector is simply skipped
                pts = project_2d(vectors)
                return VectorProjectResponse(ok=True, points=[
                    VectorPoint(x=round(px, 4), y=round(py, 4), label=lab, is_query=q)
                    for (px, py), lab, q in zip(pts, labels, is_query)
                ])
            except HTTPException as exc:
                return VectorProjectResponse(ok=False, error=str(exc.detail))
            except Exception as exc:
                return VectorProjectResponse(ok=False, error=str(exc))

    @app.delete("/coins/{coin_id}")
    def delete_coin_endpoint(coin_id: int):
        """Permanently delete a coin: DB row, files (photos, vectors, heatmaps,
        layers, diff) and its FAISS index entries. Duplicates that pointed at
        the coin are detached (etalon_id -> NULL)."""
        if _coin_row(coin_id) is None:
            raise HTTPException(status_code=404, detail="coin not found")
        info = STORAGE.delete_coin(coin_id)
        SEARCH.remove_coin(coin_id)
        return {"ok": True, "coin_id": coin_id, **info}

    @app.get("/compare/image")
    def compare_image_endpoint(coin_id: int, etalon_coin_id: int, side: str):
        """Transparent diff layer between the coin and its etalon (one side):
        direct |a - b| of the two raw crop photos, no rotation alignment
        (the card aligns the etalon photo manually).  White pixels whose
        alpha follows the diff intensity (0 outside the coin disc); the card
        tints the grayscale draft client-side (color/opacity settings)."""
        import cv2  # type: ignore

        try:
            qpath = STORAGE.photo_path(coin_id, side)
            epath = STORAGE.photo_path(etalon_coin_id, side)
            if not qpath.exists() or not epath.exists():
                raise FileNotFoundError(f"missing photos: {qpath} / {epath}")
            query = _read_bgr(str(qpath))
            etalon = _read_bgr(str(epath))
            hq, wq = query.shape[:2]
            if etalon.shape[:2] != (hq, wq):
                etalon = cv2.resize(etalon, (wq, hq), interpolation=cv2.INTER_LINEAR)
            ga = cv2.cvtColor(query, cv2.COLOR_BGR2GRAY).astype("float32")
            gb = cv2.cvtColor(etalon, cv2.COLOR_BGR2GRAY).astype("float32")
            d = np.abs(ga - gb)
            # The tight square crop: the coin is the inscribed circle.
            r = int(0.498 * min(hq, wq))
            y, x = np.ogrid[:hq, :wq]
            inside = (x - wq / 2) ** 2 + (y - hq / 2) ** 2 <= r * r
            peak = float(d[inside].max()) if inside.any() else 0.0
            if peak > 1e-6:
                d = d / peak * 255.0
            d = np.where(inside, np.clip(d, 0, 255), 0).astype("uint8")
        except Exception as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        rgba = np.zeros((hq, wq, 4), dtype="uint8")
        rgba[..., :3] = 255
        rgba[..., 3] = d
        ok, buf = cv2.imencode(".png", rgba)
        if not ok:
            raise HTTPException(status_code=500, detail="could not encode PNG")
        return Response(content=buf.tobytes(), media_type="image/png")

    @app.post("/vector/regenerate", response_model=VectorRegenResponse)
    def vector_regenerate_endpoint(req: VectorRegenRequest):
        """Re-embed the stored photo(s) of a coin, replace its .npy vector and
        refresh the FAISS entry (an etalon has no heatmap to rebuild, but it
        always has a vector)."""
        with _GPU_LOCK:
            try:
                sides = [req.side] if req.side else ("obverse", "reverse")
                done: list[str] = []
                dim = None
                for side in sides:
                    photo = STORAGE.photo_path(req.coin_id, side)
                    if not photo.exists():
                        continue
                    vec = _gpu_embed(str(photo))
                    vpath = STORAGE.vector_path(req.coin_id, side)
                    np.save(str(vpath), vec.astype("float32"))
                    SEARCH.add_vector(req.coin_id, side, vec)
                    done.append(side)
                    dim = int(vec.shape[0])
                SEARCH.persist()
                if not done:
                    return VectorRegenResponse(ok=False, coin_id=req.coin_id, error="no stored photos")
                return VectorRegenResponse(ok=True, coin_id=req.coin_id, sides=done, dim=dim)
            except HTTPException as exc:
                return VectorRegenResponse(ok=False, coin_id=req.coin_id, error=str(exc.detail))
            except Exception as exc:
                return VectorRegenResponse(ok=False, coin_id=req.coin_id, error=str(exc))

    @app.post("/numista/search", response_model=NumistaSearchResponse)
    def numista_search_endpoint(req: NumistaSearchRequest):
        items = NUMISTA.search(req.query, req.limit)
        if items and items[0].get("error"):
            return NumistaSearchResponse(query=req.query, items=[], error=items[0]["error"])
        return NumistaSearchResponse(query=req.query, items=items)

    @app.post("/numista/parse")
    def numista_parse_endpoint(payload: dict):
        link = payload.get("link", "")
        try:
            if payload.get("fetch_meta"):
                return NUMISTA.fetch_meta(link)
            return parse_manual_numista_link(link)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @app.on_event("shutdown")
    def _shutdown_worker() -> None:
        """Kill the GPU worker on backend exit. It would idle-exit within 60 s
        on its own (and also on stdin EOF when this process dies), but a clean
        shutdown should not leave VRAM parked for no reason."""
        WORKER.shutdown()

    return app


def _candidate_from_db(coin_id: int, score: float, side: str) -> dict:
    pct = max(0.0, min(100.0, float(score) * 100.0))
    row = _coin_row(coin_id)
    return {
        "coin_id": coin_id,
        "type_id": row.get("type_id") if row else None,
        "quality": row.get("quality") if row else None,
        "obverse_pct": pct if side == "obverse" else 0.0,
        "reverse_pct": pct if side == "reverse" else 0.0,
        "overall_pct": pct,
        "orientation": "A-A+R-R",
        "etalon_photo": {
            "obverse": row.get("obverse_photo") if row else None,
            "reverse": row.get("reverse_photo") if row else None,
        },
    }


def _enrich(base: dict) -> dict:
    """Attach DB metadata (type_id, quality, etalon photos) to a both-sides result."""
    row = _coin_row(base["coin_id"])
    out = dict(base)
    if row:
        out["type_id"] = row.get("type_id")
        out["quality"] = row.get("quality")
        out["etalon_photo"] = {
            "obverse": row.get("obverse_photo"),
            "reverse": row.get("reverse_photo"),
        }
    else:
        out["type_id"] = None
        out["quality"] = None
        out["etalon_photo"] = {"obverse": None, "reverse": None}
    return out


def _coin_row(coin_id: int):
    with STORAGE.connect() as con:
        cur = con.execute("SELECT * FROM coin WHERE id = ?", (coin_id,))
        row = cur.fetchone()
        return dict(row) if row else None


def _load_vector(coin_id: int, side: str) -> "np.ndarray":
    """Saved .npy vector of a coin, or a fresh embedding from its stored photo."""
    vpath = STORAGE.vector_path(coin_id, side)
    if vpath.exists():
        return np.load(str(vpath))
    return _gpu_embed(str(STORAGE.photo_path(coin_id, side)))


def _read_bgr(path: str):
    import cv2  # type: ignore

    img = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if img is None:
        raise HTTPException(status_code=400, detail=f"Could not read image: {path}")
    return img


def _write_bgr(path: Path, img) -> None:
    import cv2  # type: ignore

    path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(path), img)


app = create_app()


def main() -> None:
    import uvicorn  # type: ignore

    uvicorn.run("coinbackend.app:app", host=CONFIG.host, port=CONFIG.port, reload=False)


if __name__ == "__main__":
    main()
