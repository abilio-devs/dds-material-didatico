"""Faz o papel da estação: manda uma leitura boa, uma mudada e uma repetida."""
from os import environ
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from assinatura import assinar

CHAVE = environ.get("CHAVE_ESTACAO", "chave-de-aula")


def mandar(texto):
    pedido = Request("http://127.0.0.1:8080/leituras", texto.encode(), {"X-Aparelho": "estacao-lab2"})
    try:
        with urlopen(pedido, timeout=5) as resposta:
            return resposta.status
    except HTTPError as erro:
        return erro.code


if __name__ == "__main__":
    boa = assinar({"id": "estacao-lab2", "seq": 1, "temp_c": 29.2}, CHAVE)
    print("boa      ", mandar(boa))
    print("mudada   ", mandar(boa.replace("29.2", "19.2")))
    print("repetida ", mandar(boa))
    print("seguinte ", mandar(assinar({"id": "estacao-lab2", "seq": 2, "temp_c": 29.0}, CHAVE)))
