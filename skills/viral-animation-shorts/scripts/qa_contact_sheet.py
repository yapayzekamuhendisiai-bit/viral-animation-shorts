#!/usr/bin/env python3
"""
viral-animation-shorts — 9-Frame Vision Self-QA & Anti-Slop Telemetry Tool

Captures 9 deterministic frames across shorts.html, draws YouTube Shorts safe-zone guides
and timestamps, prints automatic OpenCV/NumPy anti-slop telemetry (brightness, dark-void %,
color saturation), and saves a high-res 3x3 contact sheet (qa_grid.png) for Vision inspection.

Usage:
  python scripts/qa_contact_sheet.py shorts.html -o qa_grid.png
"""
import argparse, base64, io
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

def launch_browser(p):
    for ch in ("msedge", "chrome", None):
        try:
            kwargs = {"headless": True}
            if ch: kwargs["channel"] = ch
            return p.chromium.launch(**kwargs)
        except Exception:
            continue
    raise RuntimeError("Edge/Chrome not found! Run 'playwright install chromium'.")

def frame_telemetry(im_rgb):
    arr = np.asarray(im_rgb, dtype=np.float32) / 255.0
    cmax = arr.max(axis=2)
    cmin = arr.min(axis=2)
    delta = cmax - cmin
    sat = np.where(cmax > 1e-6, delta / np.maximum(cmax, 1e-6), 0.0)
    val = cmax
    return float(val.mean()), float((val < 0.15).mean() * 100.0), float(sat.mean())

def make_qa_grid(html_path, out_png, cols=3, rows=3, cell_w=360, cell_h=640):
    from playwright.sync_api import sync_playwright

    html_abs = Path(html_path).resolve()
    assert html_abs.exists(), f"HTML not found: {html_abs}"
    out_abs = Path(out_png).resolve()
    out_abs.parent.mkdir(parents=True, exist_ok=True)

    n_shots = cols * rows
    shots = []
    warnings = []

    with sync_playwright() as p:
        browser = launch_browser(p)
        page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        page.goto(html_abs.as_uri(), wait_until="load")
        page.wait_for_timeout(150)

        has_api = page.evaluate("() => typeof window.__renderFrame === 'function' && !!window.__SHORTS_META")
        assert has_api, "HTML must expose window.__SHORTS_META and window.__renderFrame(t)!"
        meta = page.evaluate("() => window.__SHORTS_META")
        dur = float(meta["duration"])

        if 34.0 <= dur <= 50.0:
            warnings.append(f"DURATION WARNING: {dur:.1f}s lands in the 35-50s Death Valley! Target 18-28s or 55-64s.")

        t_start = min(0.35, dur * 0.03)
        t_end   = max(t_start + 0.5, dur - 0.45)
        times = [t_start + (t_end - t_start) * i / max(1, n_shots - 1) for i in range(n_shots)]

        vals, darks, sats = [], [], []
        for idx, t in enumerate(times, 1):
            data_url = page.evaluate("""(t) => {
                window.__renderFrame(t);
                const cv = document.querySelector('canvas');
                return cv.toDataURL('image/jpeg', 0.94);
            }""", t)
            im = Image.open(io.BytesIO(base64.b64decode(data_url.split(",", 1)[1]))).convert("RGB")
            mv, dk, ms = frame_telemetry(im)
            vals.append(mv); darks.append(dk); sats.append(ms)
            if dk > 28.0:
                warnings.append(f"Frame {idx} (t={t:.1f}s): dark_void={dk:.1f}% (>28%) — check for empty dark background!")
            if ms > 0.62:
                warnings.append(f"Frame {idx} (t={t:.1f}s): saturation={ms:.2f} (>0.62) — check for oversaturated neon slop!")

            im_s = im.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            dr = ImageDraw.Draw(im_s)
            dr.rounded_rectangle([8, 8, 122, 38], radius=8, fill=(10, 14, 24))
            dr.text((18, 15), f"#{idx} t={t:04.1f}s", fill=(250, 204, 21))
            # YouTube Shorts red safe-zone lines (bottom 18% & right 16%)
            dr.line([(0, int(cell_h * 0.82)), (cell_w, int(cell_h * 0.82))], fill=(239, 68, 68), width=2)
            dr.line([(int(cell_w * 0.84), int(cell_h * 0.42)), (int(cell_w * 0.84), cell_h)], fill=(239, 68, 68), width=2)
            shots.append(im_s)

        browser.close()

    pad = 8
    grid = Image.new("RGB", (cols * cell_w + (cols + 1) * pad, rows * cell_h + (rows + 1) * pad), (15, 20, 34))
    for idx, im in enumerate(shots):
        r, c = divmod(idx, cols)
        grid.paste(im, (pad + c * (cell_w + pad), pad + r * (cell_h + pad)))
    grid.save(out_abs)

    print(f"QA GRID READY -> {out_abs} ({n_shots} frames, dur={dur:.1f}s)")
    print(f"VISUAL TELEMETRY | brightness={np.mean(vals):.2f} (target >=0.45) | dark_void={np.mean(darks):.1f}% (target <18%) | saturation={np.mean(sats):.2f} (target 0.32-0.48)")
    if warnings:
        print("ALERTS:")
        for w in warnings:
            print("  [!] " + w)
    else:
        print("TELEMETRY PASS: Zero automated slop/duration alerts. Inspect qa_grid.png visually now!")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("html", help="Path to skill-compliant shorts.html")
    ap.add_argument("-o", "--output", default="qa_grid.png", help="Output 3x3 QA image")
    args = ap.parse_args()
    make_qa_grid(args.html, args.output)
