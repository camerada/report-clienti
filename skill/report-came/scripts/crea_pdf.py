#!/usr/bin/env python3
"""Crea il PDF di un report CAME da un HTML scritto col modello (assets/modello.html).

Uso:  python3 crea_pdf.py report.html Report.pdf

L'HTML collega "came.css" e "logo-came.png" per nome: lo script lo copia in una cartella temporanea
insieme a stile, logo e font della skill (piu' le immagini che stanno accanto all'HTML), poi lo stampa.
Motori, nell'ordine: Google Chrome / Chromium installato, Playwright (Chromium), WeasyPrint.
Niente viene scaricato da internet: i font sono nella skill.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / "assets"
IMMAGINI = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif"}

CHROME = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
]


def prepara(html: Path, cartella: Path) -> Path:
    shutil.copy(ASSETS / "came.css", cartella)
    shutil.copy(ASSETS / "logo-came.png", cartella)
    shutil.copytree(ASSETS / "font", cartella / "font")
    for f in html.parent.iterdir():
        if f.suffix.lower() in IMMAGINI and f.name != "logo-came.png":
            shutil.copy(f, cartella)
    dest = cartella / "report.html"
    shutil.copy(html, dest)
    return dest


def con_chrome(pagina: Path, pdf: Path) -> bool:
    for c in CHROME:
        exe = c if Path(c).is_file() else shutil.which(c)
        if not exe:
            continue
        cmd = [exe, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
               "--allow-file-access-from-files", "--virtual-time-budget=5000",
               f"--print-to-pdf={pdf}", pagina.as_uri()]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        if pdf.exists() and pdf.stat().st_size > 0:
            return True
    return False


def con_playwright(pagina: Path, pdf: Path) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(args=["--allow-file-access-from-files"])
            pg = b.new_page()
            pg.goto(pagina.as_uri(), wait_until="networkidle")
            pg.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
            b.close()
    except Exception as e:  # browser non installato, ecc.
        print(f"Playwright non disponibile: {e}", file=sys.stderr)
        return False
    return pdf.exists() and pdf.stat().st_size > 0


def con_weasyprint(pagina: Path, pdf: Path) -> bool:
    try:
        from weasyprint import HTML
    except ImportError:
        return False
    HTML(filename=str(pagina)).write_pdf(str(pdf))
    return pdf.exists() and pdf.stat().st_size > 0


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        return 1
    html = Path(sys.argv[1]).resolve()
    pdf = Path(sys.argv[2]).resolve()
    if not html.is_file():
        print(f"Non trovo {html}", file=sys.stderr)
        return 1
    pdf.parent.mkdir(parents=True, exist_ok=True)
    if pdf.exists():
        pdf.unlink()
    with tempfile.TemporaryDirectory() as t:
        pagina = prepara(html, Path(t))
        for nome, motore in (("Chrome", con_chrome), ("Playwright", con_playwright), ("WeasyPrint", con_weasyprint)):
            if motore(pagina, pdf):
                print(f"{pdf}  (motore: {nome})")
                return 0
    print("Nessun motore PDF disponibile: serve Google Chrome/Chromium, oppure "
          "`pip install playwright && playwright install chromium`, oppure `pip install weasyprint`.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
