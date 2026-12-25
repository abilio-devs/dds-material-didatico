"""Faz um pedido ao servidor da aula. Exemplo: python pedir.py denise /chamados/17"""
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def pedir(quem, caminho):
    """Pede uma página com a chave da pessoa."""
    pedido = Request("http://localhost:8010" + caminho,
                     headers={"Authorization": f"Bearer chave-{quem}"})
    try:
        with urlopen(pedido, timeout=5) as resposta:
            return resposta.status, json.load(resposta)
    except HTTPError as erro:
        return erro.code, json.load(erro)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Use: python pedir.py denise /chamados/17")
    try:
        print(*pedir(*sys.argv[1:]))
    except URLError:
        print("Ninguém responde. Ligue o servidor em outro terminal: python servidor.py")
