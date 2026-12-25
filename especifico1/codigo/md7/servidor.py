"""Um servidor pequeno do help desk. Ele confere quem entra, e esquece o resto."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

# Chaves inventadas, só para a aula. Num sistema, elas nunca ficam no código.
PESSOAS = {
    "chave-denise": ("Denise", "solicitante"),
    "chave-rafael": ("Rafael", "solicitante"),
    "chave-carla": ("Carla", "técnico"),
    "chave-sensor": ("Sensor do Lab 2", "sensor"),
}


def dados_iniciais():
    """Dois chamados, de pessoas diferentes."""
    return {17: {"numero": 17, "dono": "Denise", "texto": "Projetor sem som"},
            18: {"numero": 18, "dono": "Rafael", "texto": "Trocar a senha do e-mail"}}


CHAMADOS = dados_iniciais()


def ver_lista(nome, perfil):
    """RN06: quem abre vê só os seus."""
    return 200, [c for c in CHAMADOS.values() if perfil == "técnico" or c["dono"] == nome]


def ver_um(nome, perfil, numero):
    """Mostra um chamado pelo número."""
    if numero not in CHAMADOS:
        return 404, {"erro": "não existe chamado com este número"}
    return 200, CHAMADOS[numero]


def receber_alerta(nome, perfil, alerta):
    """O sensor avisa, e o servidor abre um chamado."""
    if perfil != "sensor":
        return 403, {"erro": "só um sensor envia alertas"}
    numero = max(CHAMADOS) + 1
    CHAMADOS[numero] = {"numero": numero, "dono": nome,
                        "texto": f"{alerta['medida']} em {alerta['valor']} em {alerta['sala']}"}
    return 201, CHAMADOS[numero]


def responder(metodo, caminho, chave, corpo=None):
    """Recebe um pedido e devolve o código e o conteúdo da resposta."""
    if chave not in PESSOAS:
        return 401, {"erro": "entre com a sua conta"}
    nome, perfil = PESSOAS[chave]
    partes = caminho.strip("/").split("/")
    if (metodo, partes) == ("GET", ["chamados"]):
        return ver_lista(nome, perfil)
    if metodo == "GET" and partes[0] == "chamados" and len(partes) == 2 and partes[1].isdecimal():
        return ver_um(nome, perfil, int(partes[1]))
    if (metodo, partes) == ("POST", ["alertas"]):
        return receber_alerta(nome, perfil, corpo)
    return 404, {"erro": "este endereço não existe"}


class Porta(BaseHTTPRequestHandler):
    """Traduz o HTTP para a função responder. Não precisa mudar."""

    def atender(self):
        tamanho = int(self.headers.get("Content-Length") or 0)
        chave = self.headers.get("Authorization", "").removeprefix("Bearer ")
        try:
            corpo = json.loads(self.rfile.read(tamanho)) if tamanho else None
        except ValueError:
            codigo, conteudo = 400, {"erro": "a mensagem não é um JSON"}
        else:
            codigo, conteudo = responder(self.command, self.path, chave, corpo)
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(conteudo, ensure_ascii=False).encode())

    do_GET = do_POST = atender


if __name__ == "__main__":
    print("Help desk em http://localhost:8010 (Ctrl+C para parar)")
    HTTPServer(("localhost", 8010), Porta).serve_forever()
