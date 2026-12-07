"""Renderuje karuzelę (np. karuzela.html) do osobnych JPEG-ów 1080x1350 (4:5).

Każda <section class="slide"> w pliku to jeden slajd. Wynik: 1.jpg, 2.jpg… w podanym folderze.

Użycie: python3 render_karuzela.py <karuzela.html> <folder_wynikowy>
"""
import io
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

W, H = 1080, 1350


def render(html_path: str, out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": W, "height": H})
        page.goto(Path(html_path).resolve().as_uri())
        page.evaluate("document.fonts.ready.then(() => true)")
        page.wait_for_timeout(300)
        slides = page.query_selector_all("section.slide")
        if not 2 <= len(slides) <= 10:
            raise SystemExit(f"Karuzela musi mieć 2–10 slajdów, jest {len(slides)}.")
        for i, slide in enumerate(slides, start=1):
            png = slide.screenshot(type="png")
            img = Image.open(io.BytesIO(png)).convert("RGB")
            if img.size != (W, H):
                raise SystemExit(f"Slajd {i} ma rozmiar {img.size}, oczekiwano {W}x{H}.")
            path = out / f"{i}.jpg"
            img.save(path, "JPEG", quality=90, optimize=True, progressive=True)
            size_mb = path.stat().st_size / 1_000_000
            print(f"{path} {img.size[0]}x{img.size[1]} {size_mb:.2f} MB")
            if size_mb > 8:
                raise SystemExit("Plik większy niż 8 MB — Instagram go nie przyjmie.")
        browser.close()


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
