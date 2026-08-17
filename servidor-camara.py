#!/usr/bin/env python3
"""
Servidor local para o painel da Câmara.

Ele serve o camara-transparencia-corrigido.html e funciona como um pequeno
proxy para https://dadosabertos.camara.leg.br/api/v2, evitando o bloqueio
CORS que ocorre quando o HTML é aberto diretamente como file://.
"""

from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from pathlib import Path
import json
import shutil

HOST = "127.0.0.1"
PORT = 8000
BASE = "https://dadosabertos.camara.leg.br/api/v2"

ROOT = Path(__file__).resolve().parent
HTML_NAME = "camara-transparencia.html"


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urlsplit(self.path)

        if parsed.path.startswith("/api/v2"):
            self.proxy_api(parsed)
            return

        # Abre automaticamente o painel na raiz.
        if parsed.path in ("", "/"):
            self.path = "/" + HTML_NAME

        return super().do_GET()

    def proxy_api(self, parsed):
        target = BASE + parsed.path[len("/api/v2"):]
        if parsed.query:
            target += "?" + parsed.query

        try:
            req = Request(
                target,
                headers={
                    "User-Agent": "CamaraTransparenciaLocal/1.0",
                    "Accept": "application/json",
                },
            )

            with urlopen(req, timeout=30) as response:
                data = response.read()
                content_type = response.headers.get(
                    "Content-Type", "application/json; charset=utf-8"
                )

                self.send_response(response.status)
                self.send_header("Content-Type", content_type)
                self.send_header("Content-Length", str(len(data)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(data)

        except HTTPError as e:
            body = e.read()
            self.send_response(e.code)
            self.send_header(
                "Content-Type",
                e.headers.get("Content-Type", "application/json; charset=utf-8"),
            )
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        except (URLError, TimeoutError, OSError) as e:
            body = json.dumps(
                {
                    "erro": "Não foi possível acessar a API da Câmara",
                    "detalhe": str(e),
                },
                ensure_ascii=False,
            ).encode("utf-8")

            self.send_response(502)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, fmt, *args):
        print(f"[{self.log_date_time_string()}] {fmt % args}")


if __name__ == "__main__":
    import os
    os.chdir(ROOT)

    print()
    print("==============================================")
    print("  Diário do Mandato — servidor local")
    print("==============================================")
    print(f"Painel: http://{HOST}:{PORT}/")
    print("Pressione Ctrl+C para parar.")
    print()

    server = ThreadingHTTPServer((HOST, PORT), Handler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
        server.server_close()
