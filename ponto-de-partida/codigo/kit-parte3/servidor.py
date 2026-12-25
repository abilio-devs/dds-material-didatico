"""Um servidor de leituras, só para este computador. Pare com Ctrl+C."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

LEITURAS = [{"sala": "Lab 3", "temperatura": 24.5, "alerta": False}]


def problema(leitura):
    """Diz o que está errado na mensagem, ou None se ela está certa."""
    if not isinstance(leitura, dict):
        return "a mensagem precisa ser um objeto, entre chaves"
    if not isinstance(leitura.get("sala"), str) or leitura["sala"].strip() == "":
        return "falta a sala, em texto"
    if type(leitura.get("temperatura")) not in (int, float):
        return "a temperatura precisa ser um número"
    if not isinstance(leitura.get("alerta"), bool):
        return "o alerta precisa ser true ou false"
    return None


def responder(metodo, caminho, texto=""):
    """Recebe um pedido e devolve o código e o conteúdo da resposta."""
    if caminho != "/leituras":
        return 404, {"erro": "este endereço não existe"}
    if metodo == "GET":
        return 200, LEITURAS
    try:
        leitura = json.loads(texto)
    except ValueError:
        return 400, {"erro": "isto não é um JSON"}
    erro = problema(leitura)
    if erro:
        return 400, {"erro": erro}
    LEITURAS.append(leitura)
    return 201, leitura


class Porta(BaseHTTPRequestHandler):
    """Traduz o HTTP para a função responder. Não precisa mudar."""

    def atender(self):
        tamanho = int(self.headers.get("Content-Length") or 0)
        texto = self.rfile.read(tamanho).decode("utf-8", errors="replace")
        codigo, conteudo = responder(self.command, self.path, texto)
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(conteudo, ensure_ascii=False).encode())

    do_GET = do_POST = atender


if __name__ == "__main__":
    print("Leituras em http://localhost:8020/leituras (Ctrl+C para parar)")
    HTTPServer(("localhost", 8020), Porta).serve_forever()
