# -*- coding: utf-8 -*-
"""Batch OCR of all scanned coin-catalog PDFs (sequential).

Finds each PDF by filename under E:\\ai_tmpCat\\extracted (Unicode-safe),
runs ocrpdf.exe with the right language, writes text to E:\\ai_tmpCat\\ocr_out.
Usage: python _run_all.py
"""
import io
import os
import subprocess
import sys
import time

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

EXE = r"E:\CoinDetailCompare\tools\ocrpdf\bin\Release\net8.0-windows10.0.19041.0\ocrpdf.exe"
ROOT = r"E:\ai_tmpCat\extracted"
OUTDIR = r"E:\ai_tmpCat\ocr_out"

# filename -> OCR language
JOBS = [
    ("RedBook_63.pdf", "en-US"),
    ("SCOWC_UWC_05E.pdf", "en-US"),
    ("COEATUK_43_2008.pdf", "en-US"),
    ("Konros_MRU_1921-Date_36E.pdf", "ru-RU"),
    ("DengiRU.pdf", "ru-RU"),
    ("SKMRU_1_1699-1740.pdf", "ru-RU"),
    ("SKMRU_2_1740-1917.pdf", "ru-RU"),
]


def find_pdf(name):
    for root, _dirs, files in os.walk(ROOT):
        if name in files:
            return os.path.join(root, name)
    return None


SENTINEL = "=== OCR COMPLETE ==="


def is_complete(out_path):
    """Файл готов, если последняя непустая строка — sentinel завершения."""
    if not os.path.exists(out_path):
        return False
    try:
        with open(out_path, encoding="utf-8") as f:
            lines = [ln.rstrip() for ln in f if ln.strip()]
        return bool(lines) and lines[-1] == SENTINEL
    except OSError:
        return False


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    for name, lang in JOBS:
        pdf = find_pdf(name)
        if not pdf:
            print(f"MISSING {name}")
            continue
        base = os.path.splitext(name)[0]
        out = os.path.join(OUTDIR, base + ".txt")
        if is_complete(out):
            print(f"SKIP (already complete) {name}")
            continue
        print(f"\n=== OCR {name} ({lang}) -> {out} ===", flush=True)
        t0 = time.time()
        # count=999999 -> all pages (avoids '-1' shell-parsing issues)
        # errors="replace": ocrpdf печатает часть сообщений в OEM-кодировке консоли,
        # иначе subprocess падает с UnicodeDecodeError на байтах >0x7F
        r = subprocess.run([EXE, pdf, out, lang, "0", "999999", "3.0"],
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        tail = (r.stdout or "").strip().splitlines()
        for ln in tail[-3:]:
            print("  " + ln)
        if r.returncode != 0:
            print(f"  !! exit {r.returncode}: {(r.stderr or '')[:200]}")
        print(f"  elapsed {time.time()-t0:.0f}s", flush=True)
    print("\nALL DONE")


if __name__ == "__main__":
    main()