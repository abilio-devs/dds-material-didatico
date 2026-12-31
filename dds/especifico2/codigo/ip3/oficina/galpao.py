"""As pesagens do galpão. Quem valida usa por fora. Uso: python galpao.py"""
import base64
import csv
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

PASTA = Path(__file__).parent
ACESSO = "Basic " + base64.b64encode(b"galpao:treino").decode()
PESAGENS = list(csv.DictReader((PASTA / "sistema.csv").read_text(encoding="utf-8").splitlines(), delimiter=";"))


class Atendente(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/saude":
            self.responder(200, {"situacao": "de pé", "versao": "2.0"})
        elif self.path == "/pesagens.csv":
            self.responder(200, PESAGENS)
        elif self.headers.get("Authorization") != ACESSO:
            self.responder(401, {"erro": "quem é?"})
        elif self.path == "/pesagens":
            self.responder(200, PESAGENS)
        else:
            self.responder(404, {"erro": "não existe"})

    def do_POST(self):
        dados = parse_qs(self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode("utf-8", "replace"))
        if self.headers.get("Authorization") != ACESSO:
            return self.responder(401, {"erro": "quem é?"})
        try:
            peso = float(dados["quilos"][0])
        except (KeyError, ValueError):
            return self.responder(400, {"erro": "diga o peso"})
        if peso <= 0:
            return self.responder(400, {"erro": "o peso precisa ser maior que zero"})
        return self.responder(201, {"guardado": peso})

    def responder(self, codigo, conteudo):
        corpo = json.dumps(conteudo, ensure_ascii=False, indent=1).encode("utf-8")
        self.send_response(codigo)
        if codigo == 401:
            self.send_header("WWW-Authenticate", 'Basic realm="Galpao"')
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *partes):
        pass


if __name__ == "__main__":
    print("Pesagens em http://127.0.0.1:8098. Para desligar, Ctrl+C.")
    ThreadingHTTPServer(("127.0.0.1", 8098), Atendente).serve_forever()
