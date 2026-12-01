"""Renderuje szablon HTML do JPEG gotowego na Instagram (1080x1350, 4:5).

Użycie: python3 render.py <plik.html> <wynik.jpg>
"""
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright


def render(html_path: str, out_path: str, width: int = 1080, height: int = 1350) -> None:
    html_file = Path(html_path).resolve()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": width, "height": height})
        page.goto(html_file.as_uri())
        page.wait_for_timeout(300)
        png = page.screenshot(type="png")
        browser.close()
    img = Image.open(io.BytesIO(png)).convert("RGB")
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=90, optimize=True, progressive=True)
    size_mb = out.stat().st_size / 1_000_000
    print(f"{out} {img.size[0]}x{img.size[1]} {size_mb:.2f} MB")
    if size_mb > 8:
        raise SystemExit("Plik większy niż 8 MB — Instagram go nie przyjmie.")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
