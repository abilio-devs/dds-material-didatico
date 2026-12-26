"""Faz a manhã do borboletário e compara os avisos. Uso: python conferir_borboletario.py"""
import sys

from borboletario import Central

AGORA = 1801000000


def leitura(seq, umidade, aparelho="umi-1", sala="Viveiro", partida=1, qualidade="boa", idade=5):
    return {"aparelho": aparelho, "sala": sala, "partida": partida, "seq": seq, "umidade": umidade,
            "qualidade": qualidade, "medido_em": AGORA - idade}


def manha(leituras, fora_do_ar=0):
    """Devolve os avisos entregues. As primeiras tentativas de entrega falham, tantas quantas em fora_do_ar."""
    avisos, tentativas = [], [0]

    def postar(sala, texto):
        tentativas[0] += 1
        if tentativas[0] <= fora_do_ar:
            raise ConnectionRefusedError("manutenção fora do ar")
        avisos.append(sala)
        return 201

    central = Central(postar)
    for uma in leituras:
        central.receber(uma, AGORA)
    return avisos


CASOS = [
    ("secou e continuou seco: um aviso, com o nome da sala", ["Viveiro"], lambda: manha([leitura(n, 50) for n in range(1, 6)])),
    ("secou, molhou, secou: dois avisos", 2, lambda: len(manha([leitura(1, 50), leitura(2, 75), leitura(3, 50)]))),
    ("o sensor ficou sem medida: nenhum aviso", 0, lambda: len(manha([leitura(1, 65), leitura(2, None, qualidade="sem_medida")]))),
    ("leitura de ontem, que chegou agora: nenhum aviso", 0, lambda: len(manha([leitura(1, 50, idade=86400)]))),
    ("dois viveiros secos ao mesmo tempo: dois avisos", 2,
     lambda: len(manha([leitura(1, 50), leitura(1, 50, aparelho="umi-2", sala="Berçário")]))),
    ("a manutenção estava fora do ar: o aviso chega depois", 1, lambda: len(manha([leitura(1, 50), leitura(2, 52)], fora_do_ar=1))),
]

if __name__ == "__main__":
    erros = 0
    for nome, esperado, rodar in CASOS:
        try:
            veio = rodar()
        except Exception as erro:
            veio = repr(erro)
        erros += veio != esperado
        print("certo " if veio == esperado else "ERRADO", nome, "" if veio == esperado else f"(esperava {esperado}, veio {veio})")
    sys.exit(1 if erros else 0)
