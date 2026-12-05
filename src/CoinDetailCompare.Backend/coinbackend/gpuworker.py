"""Short-lived GPU worker: runs every heavy model job in a separate process.

Why a separate process (memory discipline, round 2)
---------------------------------------------------
The ViT-H+ embedding model costs ~5 GB of private bytes just to LOAD on the
CPU (weights in RAM before the CUDA upload), and neither the allocator nor
torch returns that RAM afterwards: measured live, even after the in-process
idle release dropped the model and emptied the caching-allocator pool, the
backend process still held ~1.6 GB of RAM. The CUDA context (~0.3-0.5 GB)
cannot be destroyed at all without process exit.

So ALL GPU work (embedding, anomaly detection) is delegated by app.py to
this process, which:
  - loads the models lazily on the first request (never at startup),
  - serves requests over a tiny JSON line protocol on stdio
    ({"id", "action", "payload"} in -> {"id", "result"|"error"} out),
  - exits by itself 60 s after the last request; the OS then reclaims 100%
    of its RAM and VRAM, CUDA context included.

stdout is the PROTOCOL CHANNEL: diagnostics go to stderr only. The parent
(app.py) never imports torch at all.
"""
from __future__ import annotations

import json
import os
import sys
import threading
import time

IDLE_SECONDS = 60.0  # worker exits this long after the last real request

_cfg = None
_embedder = None
_embedder_lock = threading.Lock()
_detector = None
_detector_lock = threading.Lock()
_last_request = time.monotonic()
_idle_timer: threading.Timer | None = None
_idle_lock = threading.Lock()


def _log(line: str) -> None:
    # stderr ONLY: stdout carries the JSON protocol.
    print(f"[gpu-worker] {line}", file=sys.stderr, flush=True)


def _config():
    global _cfg
    if _cfg is None:
        from .config import Config

        _cfg = Config.load()
    return _cfg


# ---- lazy model access ----------------------------------------------------
def _get_embedder():
    """Load the embedding model once (thread-safe).

    get_embedder() loads the weights onto the CPU and probes the dim there
    (no CUDA context). The model then moves to CUDA ONCE, verified by a tiny
    op (kernels may be missing for the GPU's compute capability); without a
    working GPU it simply stays on the CPU. The worker process is short-lived
    by design, so there is no idle watchdog inside: process exit IS the
    release.
    """
    global _embedder
    if _embedder is None:
        with _embedder_lock:
            if _embedder is None:
                from .embed import get_embedder

                cfg = _config()
                emb = get_embedder(cfg)
                try:
                    import torch  # type: ignore

                    if cfg.device == "gpu" and torch.cuda.is_available():
                        probe = torch.zeros(1, device="cuda")
                        _ = probe + 1  # verified: this build has GPU kernels
                        model = getattr(emb, "model", None)
                        if model is not None and hasattr(model, "set_device"):
                            model.set_device(torch.device("cuda"))
                            _log("embedder on cuda")
                except Exception:
                    pass  # stay on CPU
                _embedder = emb
                _log(f"embedder ready: name={emb.name} dim={emb.dim}")
    return _embedder


class _DetectorEmbedder:
    """Lazy embedder facade for AnomalyDetector (the patch-level fallback
    embeds query patches through it; production backends ignore it)."""

    @property
    def model(self):
        return getattr(_get_embedder(), "model", None)

    def embed_image(self, img):
        return _get_embedder().embed_image(img)


def _get_detector():
    global _detector
    if _detector is None:
        with _detector_lock:
            if _detector is None:
                from .anomaly import AnomalyDetector
                from .storage import Storage

                cfg = _config()
                _detector = AnomalyDetector(cfg, Storage(cfg), _DetectorEmbedder())
    return _detector


# ---- idle self-exit --------------------------------------------------------
def _touch() -> None:
    """Record a request and (re)arm the idle-exit timer from now."""
    global _last_request, _idle_timer
    _last_request = time.monotonic()
    with _idle_lock:
        if _idle_timer is not None:
            _idle_timer.cancel()
        timer = threading.Timer(IDLE_SECONDS, _idle_check)
        timer.daemon = True
        _idle_timer = timer
        timer.start()


def _idle_check() -> None:
    # Re-check: a request may have arrived between arming and firing.
    if time.monotonic() - _last_request >= IDLE_SECONDS:
        _log(f"idle {IDLE_SECONDS:.0f}s - exiting; RAM+VRAM (CUDA context included) returned to the OS")
        os._exit(0)  # timer thread: sys.exit() would not end the process
    _touch()


# ---- request handlers ------------------------------------------------------
def _handle_embed(payload: dict) -> dict:
    """Embed one image file; returns the vector + its real dimension."""
    import cv2  # type: ignore

    path = str(payload.get("path") or "")
    img = cv2.imread(path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {path}")
    vec = _get_embedder().embed_image(img)
    return {"vector": [float(x) for x in vec], "dim": int(vec.shape[0])}


def _handle_anomaly(payload: dict) -> dict:
    from .contracts import AnomalyRequest

    req = AnomalyRequest(**payload)
    return _get_detector().detect(
        crop_path=req.crop_path,
        side=req.side,
        reference_ids=req.reference_ids,
        heatmap_size=req.heatmap_size,
        threshold=req.threshold,
        coin_id=req.coin_id,
        device=req.device,
        patch_grid=req.patch_grid,
    )


def _handle_stats(payload: dict) -> dict:
    """Diagnostics (read-only, does NOT re-arm the idle timer).

    torch.cuda.memory_* INITIALISE the CUDA context, so they are only read
    when the context already exists; an uninitialized context holds nothing.
    """
    out = {
        "alive": True,
        "pid": os.getpid(),
        "embedder_loaded": _embedder is not None,
        "seconds_since_last_request": round(time.monotonic() - _last_request, 1),
    }
    try:
        import torch  # type: ignore

        out["cuda_available"] = torch.cuda.is_available()
        if torch.cuda.is_available() and torch.cuda.is_initialized():
            out["allocated_mb"] = round(torch.cuda.memory_allocated() / 1e6, 1)
            out["reserved_mb"] = round(torch.cuda.memory_reserved() / 1e6, 1)
        else:
            out["allocated_mb"] = 0.0
            out["reserved_mb"] = 0.0
    except Exception as exc:
        out["torch_error"] = str(exc)
    if _detector is not None and _detector._backend is not None:
        out["anomaly_backend"] = _detector._backend[0]
    return out


_ACTIONS = {
    "embed_image": _handle_embed,
    "anomaly": _handle_anomaly,
    "stats": _handle_stats,
}


def _emit(obj: dict) -> None:
    try:
        print(json.dumps(obj), flush=True)
    except (ValueError, TypeError) as exc:
        print(
            json.dumps({"id": obj.get("id"), "error": f"unserializable response: {exc}"}),
            flush=True,
        )


def main() -> None:
    _touch()  # backstop: a worker that never gets a request still exits
    _log(f"running (idle-exit after {IDLE_SECONDS:.0f}s)")
    for line in sys.stdin:  # EOF (parent gone) ends the loop -> worker exits
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            _emit({"id": None, "error": f"bad request: {exc}"})
            continue
        rid = req.get("id")
        action = str(req.get("action") or "")
        handler = _ACTIONS.get(action)
        if handler is None:
            _emit({"id": rid, "error": f"unknown action {action!r}"})
            continue
        if action != "stats":  # diagnostics must not keep the worker warm
            _touch()
        try:
            result = handler(req.get("payload") or {})
        except Exception as exc:  # noqa: BLE001 - the error IS the response
            result = None
            _emit({"id": rid, "error": f"{type(exc).__name__}: {exc}"})
            continue
        _emit({"id": rid, "result": result})


if __name__ == "__main__":
    main()
