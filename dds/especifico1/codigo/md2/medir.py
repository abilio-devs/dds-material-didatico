"""Mede quanto o seu computador leva para ler e filtrar 5000 chamados."""
import json
import time

from tempos import percentual_dentro

QUANTOS = 5000
VEZES = 40


def criar_chamados(quantos):
    """Inventa chamados: um a cada quatro fica aberto."""
    return [{"numero": n, "sala": 100 + n % 20,
             "situacao": "aberto" if n % 4 == 0 else "fechado"}
            for n in range(1, quantos + 1)]


def listar_abertos(caminho):
    """Lê o arquivo e devolve só os chamados abertos."""
    with open(caminho, encoding="utf-8") as arquivo:
        return [c for c in json.load(arquivo) if c["situacao"] == "aberto"]


def medir(acao, vezes):
    """Executa a ação várias vezes e devolve os segundos de cada uma."""
    tempos = []
    for _ in range(vezes):
        inicio = time.perf_counter()
        acao()
        tempos.append(time.perf_counter() - inicio)
    return tempos


if __name__ == "__main__":
    with open("banco_teste.json", "w", encoding="utf-8") as arquivo:
        json.dump(criar_chamados(QUANTOS), arquivo)
    tempos = medir(lambda: listar_abertos("banco_teste.json"), VEZES)
    print(f"{len(listar_abertos('banco_teste.json'))} abertos de {QUANTOS}")
    print(f"pior de {VEZES}: {max(tempos) * 1000:.1f} ms")
    print(f"em até 2 s: {percentual_dentro(tempos, 2):.0f}%")
