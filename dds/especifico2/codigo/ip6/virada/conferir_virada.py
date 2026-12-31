"""Confere a 2.0 por fora, na hora da virada, e guarda as provas em virada.csv.

Uso: python conferir_virada.py ENDERECO COMMIT QUANTOS NUMERO "TEXTO"
     QUANTOS chamados devem existir, e o de NUMERO deve ter exatamente o TEXTO.
A conta vem de ACESSO_USUARIO e ACESSO_SENHA. Este programa só lê: não abre nem muda chamado."""
import csv
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime


class Visita:
    """Um navegador de bolso: guarda os cookies e devolve (código, texto)."""

    def __init__(self, casa):
        self.casa = casa.rstrip("/")
        self.cookies = {}

    def pedir(self, caminho, formulario=None):
        dados = urllib.parse.urlencode(formulario).encode() if formulario else None
        pedido = urllib.request.Request(self.casa + caminho, data=dados)
        if self.cookies:
            pedido.add_header("Cookie", "; ".join(f"{n}={v}" for n, v in self.cookies.items()))
        if formulario:
            pedido.add_header("X-XSRF-TOKEN", self.cookies.get("XSRF-TOKEN", ""))
        try:
            resposta = urllib.request.urlopen(pedido, timeout=180)
        except urllib.error.HTTPError as erro:
            resposta = erro
        with resposta:
            for cookie in resposta.headers.get_all("Set-Cookie") or []:
                nome, _, valor = cookie.split(";")[0].partition("=")
                self.cookies[nome] = valor
            return resposta.status, resposta.read().decode("utf-8", "replace")


def conferir(casa, commit, quantos, numero, texto):
    """Devolve as linhas (o quê, esperado, obtido)."""
    v = Visita(casa)
    codigo, corpo = v.pedir("/api/saude")
    versao = json.loads(corpo)["versao"] if codigo == 200 else f"código {codigo}"
    linhas = [("a versão é a combinada", commit[:7], versao[:7]),
              ("a página abre", 200, v.pedir("/")[0]),
              ("um endereço de dentro também abre", 200, v.pedir(f"/chamados/{numero}")[0]),
              ("sem conta, os chamados não aparecem", 401, v.pedir("/api/chamados")[0])]
    entrada = {"usuario": os.environ.get("ACESSO_USUARIO", ""), "senha": os.environ.get("ACESSO_SENHA", "")}
    linhas.append(("a conta entra", 204, v.pedir("/api/entrar", entrada)[0]))
    codigo, corpo = v.pedir("/api/chamados")
    chamados = json.loads(corpo) if codigo == 200 else []
    linhas.append(("a quantidade de chamados", quantos, len(chamados)))
    achados = [c["problema"] for c in chamados if c["numero"] == numero]
    linhas.append((f"o chamado {numero} chegou inteiro", texto, achados[0] if achados else "não achei"))
    return linhas


def main():
    casa, commit, quantos, numero, texto = sys.argv[1:6]
    linhas = conferir(casa, commit, int(quantos), int(numero), texto)
    novo = not os.path.exists("virada.csv")
    with open("virada.csv", "a", encoding="utf-8-sig" if novo else "utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        if novo:
            escritor.writerow(["quando", "o que", "esperado", "obtido"])
        escritor.writerows([datetime.now().isoformat(timespec="seconds"), *linha] for linha in linhas)
    falhas = 0
    for o_que, esperado, obtido in linhas:
        falhas += esperado != obtido
        print("passou" if esperado == obtido else "FALHOU", f" {o_que}: esperado {esperado}, veio {obtido}")
    print("\nPode decidir: seguir" if not falhas else f"\n{falhas} falha(s). Olhe o relógio e decida")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
