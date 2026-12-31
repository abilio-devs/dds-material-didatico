"""Valida o Help Desk 1.0 que está no ar e guarda as provas em evidencias.csv.

Uso: python validar.py ENDERECO VERSAO          valida tudo
     python validar.py ENDERECO --existe 12     confere se o chamado 12 sobreviveu a um reinício
O usuário e a senha vêm de ACESSO_USUARIO e ACESSO_SENHA. Os chamados criados começam com [VALIDAÇÃO].
"""
import base64
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime

from provas import BRASILIA, hora_certa, linha, prazo_certo, resumo

TEXTO = "[VALIDAÇÃO] A maçã do João não é pão: 100% “às avessas”"


class Casa:
    """Conversa com o sistema no ar."""

    def __init__(self, base):
        self.base = base.rstrip("/")
        usuario, senha = os.environ.get("ACESSO_USUARIO", ""), os.environ.get("ACESSO_SENHA", "")
        self.acesso = "Basic " + base64.b64encode(f"{usuario}:{senha}".encode("utf-8")).decode("ascii")

    def pedir(self, caminho, dados=None, com_senha=True, metodo=None):
        """Devolve o código e o conteúdo. Espera até 2 minutos, porque a casa pode estar dormindo."""
        corpo = urllib.parse.urlencode(dados).encode("ascii") if dados is not None else None
        pedido = urllib.request.Request(self.base + caminho, data=corpo, method=metodo)
        if com_senha:
            pedido.add_header("Authorization", self.acesso)
        try:
            with urllib.request.urlopen(pedido, timeout=120) as resposta:
                codigo, texto = resposta.status, resposta.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as erro:
            codigo, texto = erro.code, erro.read().decode("utf-8", "replace")
        try:
            return codigo, json.loads(texto)
        except ValueError:
            return codigo, texto


def agora():
    return datetime.now(BRASILIA).replace(tzinfo=None, microsecond=0)


def validar(casa, versao):
    """Faz os pedidos, na ordem, e devolve as linhas e o número do chamado criado."""
    linhas = []

    def anotar(item, esperado, obtido):
        linhas.append(linha(item, esperado, obtido, agora()))
        print(f"{linhas[-1]['situacao']:<7} {item}: esperado {esperado}, veio {obtido}")

    comeco = time.monotonic()
    codigo, saude = casa.pedir("/saude", com_senha=False)
    print(f"        a primeira resposta levou {time.monotonic() - comeco:.1f} s")
    anotar("está de pé", 200, codigo)
    anotar("a versão é a combinada", versao, saude.get("versao", "não diz") if isinstance(saude, dict) else "não diz")
    anotar("sem senha, não entra", 401, casa.pedir("/api/chamados", com_senha=False)[0])

    codigo, novo = casa.pedir("/api/chamados", {"sala": "Sala de validação", "problema": TEXTO, "salaInteira": "s", "impede": "s"})
    anotar("abre um chamado", 201, codigo)
    if codigo != 201:
        return linhas, None
    anotar("o texto volta igual", TEXTO, novo["problema"])
    anotar("sala inteira é prioridade alta", "alta", novo["prioridade"])
    anotar("a hora é a do relógio", "sim", "sim" if hora_certa(novo["abertoEm"], agora()) else "não: " + novo["abertoEm"])
    anotar("o prazo vem da prioridade", "sim", "sim" if prazo_certo(novo) else "não: " + novo["venceEm"])

    longo = "[VALIDAÇÃO] ".ljust(300, "x")
    codigo, grande = casa.pedir("/api/chamados", {"sala": "Sala de validação", "problema": longo, "salaInteira": "n", "impede": "n"})
    anotar("300 letras cabem", 201, codigo)
    anotar("301 letras não cabem", 400,
           casa.pedir("/api/chamados", {"sala": "Sala de validação", "problema": longo + "x", "salaInteira": "n", "impede": "n"})[0])

    numero = novo["numero"]
    for passo in ("assumir", "resolver", "confirmar"):
        codigo, depois = casa.pedir(f"/api/chamados/{numero}/{passo}", {})
    anotar("vai de aberto a fechado", "FECHADO", depois.get("situacao", codigo) if isinstance(depois, dict) else codigo)
    anotar("fechado não se assume", 409, casa.pedir(f"/api/chamados/{numero}/assumir", {})[0])
    if isinstance(grande, dict) and "numero" in grande:
        for passo in ("assumir", "resolver", "confirmar"):
            casa.pedir(f"/api/chamados/{grande['numero']}/{passo}", {})
    return linhas, numero


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # o Git Bash nem sempre conhece todos os sinais
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    casa = Casa(sys.argv[1])
    if sys.argv[2] == "--existe":
        codigo, chamado = casa.pedir(f"/api/chamados/{sys.argv[3]}")
        linhas = [linha(f"o chamado {sys.argv[3]} sobreviveu ao reinício", 200, codigo, agora())]
        print(linhas[0]["situacao"], linhas[0]["item"])
    else:
        linhas, numero = validar(casa, sys.argv[2])
        print(f"\nAnote: o chamado {numero} precisa existir depois de um reinício")
    novo_arquivo = not os.path.exists("evidencias.csv")
    with open("evidencias.csv", "a", encoding="utf-8-sig" if novo_arquivo else "utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=["item", "esperado", "obtido", "situacao", "quando"], delimiter=";")
        if novo_arquivo:
            escritor.writeheader()
        escritor.writerows(linhas)
    passaram, total, falhas = resumo(linhas)
    print(f"{passaram} de {total}" + (". Falhou: " + "; ".join(falhas) if falhas else ". Nenhuma falha"))
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
