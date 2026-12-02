"""Renderuje animowany szablon (np. reel.html) do MP4 gotowego na Instagram Reels.

Wynik: H.264 1080x1920 (9:16), 30 kl./s, cicha ścieżka AAC 48 kHz, moov na początku pliku.
Szablon musi wystawiać window.REEL = {duration, setTime(t)} (patrz reel.html).

Użycie:
  python3 render_reel.py <reel.html> <reel.mp4> [--cover cover.jpg] [--cover-time 3.6] [--fps 30]
  python3 render_reel.py <reel.html> --frame 5.0 podglad.jpg   # jedna klatka do podglądu
"""
import argparse
import io
import subprocess
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

W, H = 1080, 1920


def open_page(p, html_path):
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    page = browser.new_page(viewport={"width": W, "height": H})
    page.add_init_script("window.__RENDER = true;")
    page.goto(Path(html_path).resolve().as_uri())
    page.evaluate("document.fonts.ready.then(() => true)")
    page.wait_for_timeout(200)
    return browser, page


def shot(page, t):
    page.evaluate(f"REEL.setTime({t})")
    return page.screenshot(type="jpeg", quality=95)


def save_jpeg(data, out):
    img = Image.open(io.BytesIO(data)).convert("RGB")
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=90, optimize=True, progressive=True)
    print(f"{out} {img.size[0]}x{img.size[1]} {out.stat().st_size / 1_000_000:.2f} MB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--cover")
    ap.add_argument("--cover-time", type=float, default=3.0)
    ap.add_argument("--frame", nargs=2, metavar=("T", "OUT"))
    args = ap.parse_args()

    with sync_playwright() as p:
        browser, page = open_page(p, args.html)
        if args.frame:
            save_jpeg(shot(page, float(args.frame[0])), args.frame[1])
            browser.close()
            return
        if not args.out:
            sys.exit("Podaj plik wynikowy .mp4")

        duration = float(page.evaluate("REEL.duration"))
        if not 8 <= duration <= 30:
            sys.exit(f"Długość {duration} s – Reels ma mieć 8–30 s.")
        n = round(duration * args.fps)
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "image2pipe", "-framerate", str(args.fps), "-c:v", "mjpeg", "-i", "-",
            "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-map", "0:v", "-map", "1:a", "-t", f"{n / args.fps:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", "-profile:v", "high", "-level", "4.1",
            "-r", str(args.fps), "-g", str(args.fps * 2),
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
            "-movflags", "+faststart", str(out),
        ]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(n):
            ff.stdin.write(shot(page, i / args.fps))
        ff.stdin.close()
        if ff.wait() != 0:
            sys.exit("ffmpeg zakończył się błędem")
        size_mb = out.stat().st_size / 1_000_000
        print(f"{out} {W}x{H} {duration:.1f} s, {n} klatek, {size_mb:.2f} MB")

        if args.cover:
            save_jpeg(shot(page, args.cover_time), args.cover)
        browser.close()


if __name__ == "__main__":
    main()
