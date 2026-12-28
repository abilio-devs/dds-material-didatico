"""Recebe leituras assinadas, só deste computador. Uso: python servidor.py   (Ctrl+C para parar)"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from os import environ

from assinatura import abrir

CHAVE = environ.get("CHAVE_ESTACAO", "chave-de-aula")  # a de verdade vem do ambiente, e não do código
ENDERECO = ("127.0.0.1", 8080)
ultimas = {}


class Leituras(BaseHTTPRequestHandler):
    def do_POST(self):
        texto = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
        try:
            aparelho = self.headers.get("X-Aparelho", "")
            leitura = abrir(texto, CHAVE, ultimas.get(aparelho, 0))
            if leitura["id"] != aparelho:
                raise ValueError("o nome não é o da mensagem")
            ultimas[aparelho] = leitura["seq"]
            print("aceita  ", leitura)
            self.responder(200, "ok")
        except (ValueError, KeyError) as erro:
            print("recusada", erro)
            self.responder(403, "recusada")  # quem errou não precisa saber o motivo

    def responder(self, codigo, texto):
        self.send_response(codigo)
        self.end_headers()
        self.wfile.write(texto.encode())

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    print("ouvindo em http://%s:%d" % ENDERECO)
    try:
        HTTPServer(ENDERECO, Leituras).serve_forever()
    except KeyboardInterrupt:
        print("parou")
