"""A API da horta comunitária, só para este computador. Uso: python horta.py"""
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORTA = 8093
canteiros = {}


def ver(numero):
    canteiro = canteiros.get(numero, {"dono": None, "regas": 0})
    return {"numero": numero, "livre": canteiro["dono"] is None, **canteiro}


def reservar(numero, dados):
    nome = str(dados.get("nome", "")).strip()
    if not 2 <= len(nome) < 30:
        return 400, {"erro": "o nome tem de 2 a 30 letras", "campo": "nome"}
    if not ver(numero)["livre"]:
        return 409, {"erro": "canteiro ocupado"}
    if sum(1 for canteiro in canteiros.values() if canteiro["dono"] == nome) > 2:
        return 409, {"erro": "cada pessoa cuida de até 2 canteiros"}
    canteiros[numero] = {"dono": nome, "regas": ver(numero)["regas"]}
    return 201, ver(numero)


def regar(numero, dados):
    if ver(numero)["livre"]:
        canteiros[numero] = {"dono": None, "regas": ver(numero)["regas"] + 1}
        return 409, {"erro": "canteiro livre não se rega"}
    canteiros[numero]["regas"] += 1
    return 200, ver(numero)


def devolver(numero, dados):
    if ver(numero)["livre"]:
        return 409, {"erro": "o canteiro já está livre"}
    canteiros[numero]["dono"] = None
    return 200, ver(numero)


ACOES = {"reservar": reservar, "regar": regar, "devolver": devolver}


class Horta(BaseHTTPRequestHandler):
    def do_GET(self):
        achado = re.fullmatch(r"/api/canteiros/(\d{1,4})", self.path)
        if not achado or not 1 <= int(achado[1]) <= 20:
            return self.responder(200, {"erro": "não existe"})
        self.responder(200, ver(int(achado[1])))

    def do_POST(self):
        corpo = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        if self.path == "/api/zerar":
            canteiros.clear()
            return self.responder(200, {"zerado": True})
        achado = re.fullmatch(r"/api/canteiros/(\d{1,4})/([a-z]+)", self.path)
        if not achado or achado[2] not in ACOES or not 1 <= int(achado[1]) <= 20:
            return self.responder(404, {"erro": "não existe"})
        try:
            dados = json.loads(corpo or b"{}")
        except ValueError:
            return self.responder(400, {"erro": "o corpo não é JSON"})
        self.responder(*ACOES[achado[2]](int(achado[1]), dados if isinstance(dados, dict) else {}))

    def responder(self, codigo, corpo):
        texto = json.dumps(corpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(texto)))
        self.end_headers()
        self.wfile.write(texto)

    def log_message(self, formato, *partes):
        """Sem uma linha por pedido no terminal."""


if __name__ == "__main__":
    print(f"A horta está em http://localhost:{PORTA}/api/canteiros/1. Para desligar, Ctrl+C.", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORTA), Horta).serve_forever()
