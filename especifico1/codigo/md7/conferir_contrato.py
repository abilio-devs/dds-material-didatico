"""Faz os mesmos pedidos a qualquer serviço de triagem, em qualquer linguagem."""
import json
import sys
from time import perf_counter
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

CASOS = [
    ("afeta a sala inteira", '{"sala_inteira": true, "impede": false}', 200, "alta", 2),
    ("sala inteira e impede", '{"sala_inteira": true, "impede": true}', 200, "alta", 2),
    ("impede uma pessoa", '{"sala_inteira": false, "impede": true}', 200, "média", 24),
    ("não impede ninguém", '{"sala_inteira": false, "impede": false}', 200, "baixa", 120),
    ("falta um campo", '{"sala_inteira": false}', 400, None, None),
    ("texto no lugar de sim/não", '{"sala_inteira": "não", "impede": false}', 400, None, None),
    ("mensagem cortada", '{"sala_inteira": true, "impe', 400, None, None),
]


def pedir(url, corpo):
    """Manda o corpo por POST. Devolve o código e o conteúdo da resposta."""
    pedido = Request(url, corpo.encode(), {"Content-Type": "application/json"})
    try:
        with urlopen(pedido, timeout=5) as resposta:
            return resposta.status, json.load(resposta)
    except HTTPError as erro:
        return erro.code, json.loads(erro.read() or b"{}")


def conferir(url):
    """Devolve a lista (nome do caso, passou?)."""
    resultados = []
    for nome, corpo, codigo, prioridade, horas in CASOS:
        veio, conteudo = pedir(url, corpo)
        passou = (veio == codigo and conteudo.get("prioridade") == prioridade
                  and conteudo.get("horas") == horas)
        resultados.append((nome, passou))
    return resultados


def tempo_medio(url, vezes=200):
    """Milésimos de segundo por pedido, em média."""
    inicio = perf_counter()
    for _ in range(vezes):
        pedir(url, CASOS[0][1])
    return (perf_counter() - inicio) * 1000 / vezes


def main(url="http://localhost:8001"):
    """Mostra o que passou e o tempo médio."""
    try:
        resultados = conferir(url)
    except URLError:
        print(f"Ninguém responde em {url}. O serviço está ligado?")
        return
    for nome, passou in resultados:
        print("passou" if passou else "FALHOU", "-", nome)
    print(f"{sum(p for _, p in resultados)} de {len(resultados)} casos;",
          f"{tempo_medio(url):.1f} ms por pedido")


if __name__ == "__main__":
    main(*sys.argv[1:2])
