"""Confere o contrato da prova prática. Ligue o sistema e rode:
python confere.py http://127.0.0.1:8080 usuario senha
Serve para qualquer linguagem: ele só conversa com os endereços. Cria materiais chamados Conferência."""
import http.cookiejar
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


class Visita:
    """Um navegador de mentira, com os próprios cookies."""

    def __init__(self, base):
        self.base = base.rstrip("/")
        self.cookies = http.cookiejar.CookieJar()
        self.abre = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies), urllib.request.ProxyHandler({}))

    def pede(self, caminho, dados=None, formulario=False):
        corpo, cabecalhos = None, {}
        if dados is not None:
            corpo = (urllib.parse.urlencode(dados) if formulario else json.dumps(dados)).encode()
            cabecalhos["Content-Type"] = "application/x-www-form-urlencoded" if formulario else "application/json"
            for cookie in self.cookies:
                if cookie.name == "XSRF-TOKEN":
                    cabecalhos["X-XSRF-TOKEN"] = cookie.value
        try:
            with self.abre.open(urllib.request.Request(self.base + caminho, corpo, cabecalhos), timeout=20) as r:
                codigo, texto = r.status, r.read()
        except urllib.error.HTTPError as erro:
            codigo, texto = erro.code, erro.read()
        try:
            return codigo, json.loads(texto)
        except ValueError:
            return codigo, None

    def entra(self, usuario, senha):
        self.pede("/api/materiais")
        codigo = self.pede("/api/entrar", {"usuario": usuario, "senha": senha}, formulario=True)[0]
        self.pede("/api/materiais")
        return codigo


def conferir(base, usuario, senha):
    marca = f"Conferência {int(time.time())}"
    eu = Visita(base)

    def material(numero):
        return next(m for m in eu.pede("/api/materiais")[1] if m["id"] == numero)

    def movimento(tipo, quantidade, numero):
        return eu.pede("/api/movimentos", {"material": numero, "tipo": tipo, "quantidade": quantidade})

    def novo(nome, minimo=10):
        return eu.pede("/api/materiais", {"nome": f"{marca} {nome}", "unidade": "unidade", "minimo": minimo})

    def fechada():
        return Visita(base).pede("/api/materiais")[0] == 401

    def entrada():
        return Visita(base).entra(usuario, senha + "x") == 401 and eu.entra(usuario, senha) in (200, 204)

    def cadastro():
        codigo, criado = novo("lona")
        return codigo == 201 and criado["saldo"] == 0 and eu.pede("/api/materiais", {"nome": " ", "unidade": "unidade", "minimo": 1})[0] == 400

    def soma():
        n = novo("corda")[1]["id"]
        return movimento("ENTRADA", 12, n)[0] == 201 and movimento("SAIDA", 5, n)[0] == 201 and material(n)["saldo"] == 7

    def nunca_negativo():
        n = novo("colchão")[1]["id"]
        movimento("ENTRADA", 3, n)
        return movimento("SAIDA", 4, n)[0] == 409 and material(n)["saldo"] == 3 and movimento("SAIDA", 3, n)[0] == 201

    def recusas():
        n = novo("balde")[1]["id"]
        movimento("ENTRADA", 3, n)
        ruins = [movimento("ENTRADA", 0, n)[0], movimento("SAIDA", -5, n)[0], movimento("DOACAO", 1, n)[0]]
        return ruins == [400, 400, 400] and movimento("ENTRADA", 1, 99999999)[0] == 404 and material(n)["saldo"] == 3

    def minimo():
        n = novo("pilha", 10)[1]["id"]
        movimento("ENTRADA", 10, n)
        igual = material(n)["abaixo"]
        movimento("SAIDA", 1, n)
        return igual is False and material(n)["abaixo"] is True

    def historico():
        n = novo("apito")[1]["id"]
        movimento("ENTRADA", 2, n)
        movimento("SAIDA", 1, n)
        codigo, linhas = eu.pede(f"/api/movimentos?material={n}")
        return codigo == 200 and [(x["tipo"], x["quantidade"], x["quem"]) for x in linhas] == [("SAIDA", 1, usuario), ("ENTRADA", 2, usuario)]

    provas = [
        ("sem entrar, a lista responde 401", fechada),
        ("senha errada 401, senha certa entra", entrada),
        ("cadastra com 201 e recusa nome vazio com 400", cadastro),
        ("entrada soma e saída subtrai", soma),
        ("saída maior que o saldo dá 409, e nada muda", nunca_negativo),
        ("quantidade ou tipo inválido dá 400, material que não existe dá 404", recusas),
        ("avisa quando fica abaixo do mínimo, e não quando fica igual", minimo),
        ("a lista de movimentos traz quem fez, do mais novo para o mais velho", historico),
    ]
    certas = 0
    for nome, prova in provas:
        try:
            passou, motivo = bool(prova()), ""
        except (LookupError, TypeError, StopIteration) as erro:
            passou, motivo = False, f"  (resposta fora do contrato: {type(erro).__name__} {erro})"
        except OSError as erro:
            passou, motivo = False, f"  (não respondeu: {erro})"
        certas += passou
        print("ok    " if passou else "FALTA ", nome + motivo)
    print(f"\n{certas} de {len(provas)}, ou {certas * 5} dos 40 pontos da API")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) != 4:
        sys.exit("uso: python confere.py http://127.0.0.1:8080 usuario senha")
    conferir(*sys.argv[1:])
