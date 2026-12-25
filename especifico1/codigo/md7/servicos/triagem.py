"""Serviço de triagem em Python. Rode: python triagem.py"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


def triar(sala_inteira, impede):
    """RN01 e RN02: a prioridade e o prazo em horas."""
    if sala_inteira:
        return {"prioridade": "alta", "horas": 2}
    if impede:
        return {"prioridade": "média", "horas": 24}
    return {"prioridade": "baixa", "horas": 120}


def responder(corpo):
    """Devolve o código da resposta e o conteúdo."""
    try:
        pedido = json.loads(corpo)
        sala, impede = pedido["sala_inteira"], pedido["impede"]
    except (ValueError, KeyError, TypeError):
        return 400, {"erro": "envie sala_inteira e impede"}
    if not isinstance(sala, bool) or not isinstance(impede, bool):
        return 400, {"erro": "sala_inteira e impede são true ou false"}
    return 200, triar(sala, impede)


class Porta(BaseHTTPRequestHandler):
    def do_POST(self):
        corpo = self.rfile.read(int(self.headers["Content-Length"]))
        codigo, conteudo = responder(corpo)
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(conteudo, ensure_ascii=False).encode())

    def log_message(self, *args):
        """Não escreve uma linha no terminal a cada pedido."""


if __name__ == "__main__":
    print("Python em http://localhost:8001 (Ctrl+C para parar)")
    HTTPServer(("localhost", 8001), Porta).serve_forever()
