"""Genera assets/img/og.png (la imagen que aparece al compartir el link).

    python herramientas/og.py

Necesita Playwright con Chromium (pip install playwright && playwright install chromium).
"""
import functools
import http.server
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
CHROME = next((p for p in ("/usr/bin/google-chrome",) if Path(p).exists()), None)


def main():
    manejador = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manejador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{servidor.server_address[1]}/herramientas/og.html"
    with sync_playwright() as pw:
        navegador = pw.chromium.launch(args=["--no-sandbox"], executable_path=CHROME) if CHROME else pw.chromium.launch(args=["--no-sandbox"])
        pagina = navegador.new_page(viewport={"width": 1200, "height": 630})
        pagina.goto(url, wait_until="networkidle")
        pagina.evaluate("document.fonts.ready")
        pagina.screenshot(path=str(RAIZ / "assets" / "img" / "og.png"))
        navegador.close()
    servidor.shutdown()
    print("listo: assets/img/og.png")


if __name__ == "__main__":
    main()
