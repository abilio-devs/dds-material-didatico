"""Liga o cursinho.py como uma hospedagem ligaria e bate na porta. Uso: python conferir_cursinho.py"""
import base64
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

PASTA = Path(__file__).parent
PORTA, SENHA = "8098", "inventada-Longa-7"


def pedir(caminho, senha=None):
    pedido = urllib.request.Request(f"http://127.0.0.1:{PORTA}{caminho}")
    if senha:
        pedido.add_header("Authorization", "Basic " + base64.b64encode(f"coord:{senha}".encode()).decode())
    try:
        with urllib.request.urlopen(pedido, timeout=5) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as erro:
        return erro.code, erro.read().decode()
    except OSError:
        return 0, ""


def ligar(**ambiente):
    limpo = {k: v for k, v in os.environ.items() if k not in ("PORT", "ENDERECO", "ACESSO_USUARIO", "ACESSO_SENHA")}
    return subprocess.Popen([sys.executable, "-u", str(PASTA / "cursinho.py")], env={**limpo, **ambiente},
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def main():
    sem = ligar(PORT="8099", ENDERECO="0.0.0.0")
    try:
        recusou = sem.wait(timeout=2) != 0
    except subprocess.TimeoutExpired:
        recusou = False
        sem.kill()
    sem.communicate()
    programa = ligar(PORT=PORTA, ENDERECO="0.0.0.0", ACESSO_USUARIO="coord", ACESSO_SENHA=SENHA)
    time.sleep(1.5)
    try:
        erro = pedir("/simulado/abc")
        provas = [
            ("a senha antiga saiu do código", "cursinho2019" not in (PASTA / "cursinho.py").read_text(encoding="utf-8")),
            ("atende na porta que vem em PORT", pedir("/")[0] == 200),
            ("aberto e sem senha, não liga", recusou),
            ("a lista pede senha, com 401", pedir("/inscritos")[0] == 401),
            ("a senha certa abre a lista", "Rosa" in pedir("/inscritos", SENHA)[1]),
            ("o dados.json não sai pela porta", pedir("/dados.json")[0] == 404),
            ("o código não sai pela porta", pedir("/cursinho.py")[0] == 404),
            ("o erro não conta segredos", erro[0] in (400, 404) and "Traceback" not in erro[1]),
        ]
    finally:
        programa.kill()
        diario = programa.communicate()[0]
    provas.append(("a senha não aparece na tela", SENHA not in diario and "cursinho2019" not in diario))
    for nome, passou in provas:
        print("ok   " if passou else "FALTA", nome)
    print(f"\n{sum(p for _, p in provas)} de {len(provas)}")
    return 0 if all(p for _, p in provas) else 1


if __name__ == "__main__":
    sys.exit(main())
