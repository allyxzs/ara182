"""Servidor local (só 127.0.0.1:1820) com API JSON e a página do quadro."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import analisar, demo
from .web import PAGINA

PORTA = 1820


class Manipulador(BaseHTTPRequestHandler):
    def _json(self, status, corpo):
        dados = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara182", "porta": PORTA})
        elif self.path == "/api/demo":
            self._json(200, demo())
        elif self.path == "/":
            dados = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)
        else:
            self._json(404, {"erro": "rota não encontrada"})

    def do_POST(self):
        if self.path != "/api/analisar":
            self._json(404, {"erro": "rota não encontrada"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
            pedido = json.loads(self.rfile.read(tamanho) or b"{}")
            self._json(200, analisar(pedido))
        except (ValueError, TypeError) as e:
            self._json(400, {"erro": str(e)})

    def log_message(self, *args):
        pass


def criar_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Manipulador)


def servir():
    print(f"ARA 182 Eletricidade Segura em http://127.0.0.1:{PORTA} (só local, Ctrl+C para sair)")
    criar_servidor().serve_forever()
