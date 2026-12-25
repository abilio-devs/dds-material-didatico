"""Faz o papel do sensor: monta uma leitura e envia para o servidor.

Exemplo: python sensor.py "Lab 2" 31.5
"""
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ENDERECO = "http://localhost:8020/leituras"
LIMITE = 30  # graus; acima disso, é alerta


def montar_leitura(sala, temperatura):
    """Devolve o dicionário que vira a mensagem: sala, temperatura e alerta."""
    return {"sala": sala}  # Passo 3: complete


def enviar(leitura):
    """Faz um POST com a leitura em JSON e devolve o código e a resposta."""
    corpo = json.dumps(leitura, ensure_ascii=False).encode()
    pedido = Request(ENDERECO, data=corpo, method="POST",
                     headers={"Content-Type": "application/json"})
    try:
        with urlopen(pedido, timeout=5) as resposta:
            return resposta.status, json.load(resposta)
    except HTTPError as erro:
        return erro.code, json.load(erro)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit('Use: python sensor.py "Lab 2" 31.5')
    try:
        print(*enviar(montar_leitura(sys.argv[1], float(sys.argv[2]))))
    except URLError:
        print("Ninguém responde. Ligue o servidor em outro terminal: python servidor.py")
