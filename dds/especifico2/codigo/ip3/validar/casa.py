"""A casa de treino: um Help Desk instalado com pressa. Quem valida não abre este arquivo.
Usuário: piloto. Senha: casa-de-treino. Uso: python casa.py"""
import base64
import json
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

ACESSO = "Basic " + base64.b64encode(b"piloto:casa-de-treino").decode()
PRAZOS = {"alta": 2, "média": 24, "baixa": 120}
PASSOS = {"assumir": ("ABERTO", "EM_ATENDIMENTO"), "resolver": ("EM_ATENDIMENTO", "RESOLVIDO"), "confirmar": ("RESOLVIDO", "FECHADO")}
CHAMADOS = {}


class Atendente(BaseHTTPRequestHandler):
    def do_GET(self):
        self.decidir({})

    def do_POST(self):
        corpo = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode("ascii", "replace")
        self.decidir({nome: valores[0] for nome, valores in parse_qs(corpo).items()})

    def decidir(self, dados):
        if self.path == "/saude":
            return self.responder(200, {"situacao": "de pé", "versao": "1.1.0"})
        if self.headers.get("Authorization") != ACESSO:
            return self.responder(401, {"erro": "quem é?"})
        partes = self.path.strip("/").split("/")
        if partes[:2] != ["api", "chamados"]:
            return self.responder(404, {"erro": "esse endereço não existe"})
        if len(partes) == 2:
            return self.abrir(dados) if self.command == "POST" else self.responder(200, list(CHAMADOS.values()))
        chamado = CHAMADOS.get(partes[2])
        if chamado is None:
            return self.responder(404, {"erro": "não achei esse chamado"})
        if len(partes) == 4:
            antes, depois = PASSOS.get(partes[3], ("", ""))
            if chamado["situacao"] != antes:
                return self.responder(409, {"erro": "o chamado está " + chamado["situacao"]})
            chamado["situacao"] = depois
            chamado["tecnico"] = "Carla"
        return self.responder(200, chamado)

    def abrir(self, dados):
        problema = dados.get("problema", "")
        if not 5 <= len(problema) <= 300 or not dados.get("sala"):
            return self.responder(400, {"erro": "dados recusados"})
        if len(problema) > 255:
            return self.responder(500, {"erro": "algo deu errado aqui"})
        prioridade = "alta" if dados.get("salaInteira") == "s" else "média" if dados.get("impede") == "s" else "baixa"
        aberto = datetime.now(timezone.utc).replace(tzinfo=None, microsecond=0)
        numero = len(CHAMADOS) + 1
        CHAMADOS[str(numero)] = {
            "numero": numero, "sala": dados["sala"], "problema": problema.encode("utf-8").decode("latin-1"),
            "prioridade": prioridade, "situacao": "ABERTO", "tecnico": None, "abertoEm": aberto.isoformat(),
            "venceEm": (aberto + timedelta(hours=PRAZOS[prioridade])).isoformat(), "atrasado": False}
        return self.responder(201, CHAMADOS[str(numero)])

    def responder(self, codigo, conteudo):
        corpo = json.dumps(conteudo, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *partes):
        pass


if __name__ == "__main__":
    print("A casa de treino está em http://127.0.0.1:8099. Para desligar, Ctrl+C.")
    ThreadingHTTPServer(("127.0.0.1", 8099), Atendente).serve_forever()
