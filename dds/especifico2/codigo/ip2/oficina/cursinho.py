"""As inscrições nos simulados do cursinho."""
import json
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PASTA = Path(__file__).parent
SENHA = "cursinho2019"


def dados():
    return json.loads((PASTA / "dados.json").read_text(encoding="utf-8"))


class Atendente(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            self.decidir()
        except Exception:
            self.responder(500, "Deu erro!\n" + traceback.format_exc() + "\nsenha: " + SENHA)

    def decidir(self):
        pedido = urlparse(self.path)
        if pedido.path == "/":
            nomes = [f"{numero}: {nome}" for numero, nome in dados()["simulados"].items()]
            self.responder(200, "Simulados\n" + "\n".join(nomes))
        elif pedido.path.startswith("/simulado/"):
            numero = pedido.path.split("/")[2]
            quantos = sum(p["simulado"] == numero for p in dados()["inscritos"])
            self.responder(200, f"{dados()['simulados'][numero]}: {quantos} inscritos")
        elif pedido.path == "/inscritos":
            senha = parse_qs(pedido.query).get("senha", [""])[0]
            if senha == SENHA:
                self.responder(200, json.dumps(dados()["inscritos"], ensure_ascii=False))
            else:
                self.responder(401, "Senha errada")
        else:
            arquivo = PASTA / pedido.path[1:]
            self.responder(200, arquivo.read_text(encoding="utf-8"))

    def responder(self, codigo, texto):
        corpo = texto.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)


if __name__ == "__main__":
    print("Ligando com a senha", SENHA)
    ThreadingHTTPServer(("127.0.0.1", 8097), Atendente).serve_forever()
