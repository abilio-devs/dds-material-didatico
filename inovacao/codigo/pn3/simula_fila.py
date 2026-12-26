"""Simula a fila do balcão com e sem o registro no sistema.
Uso: python simula_fila.py
Troque os números abaixo pelos que vocês mediram."""
import random
from statistics import mean

CLIENTES = 40            # clientes em um dia
CHEGADA = (1, 9)         # minutos entre um cliente e o próximo: mínimo e máximo
ATENDIMENTO = 3.0        # minutos para receber a roupa e cobrar
DIAS = 1000              # quantos dias inventados


def um_dia(segundos_registro, sorteio):
    """Devolve a espera de cada cliente, em minutos."""
    agora = livre = 0.0
    esperas = []
    for _ in range(CLIENTES):
        agora += sorteio.uniform(*CHEGADA)
        comeca = max(agora, livre)
        esperas.append(comeca - agora)
        livre = comeca + ATENDIMENTO + segundos_registro / 60
    return esperas


print("Registro   Espera média   Pior espera do dia, em média")
for segundos in (0, 15, 60, 120):
    sorteio = random.Random(2027)   # a mesma sequência para todos: comparação justa
    dias = [um_dia(segundos, sorteio) for _ in range(DIAS)]
    media = mean(mean(d) for d in dias)
    pior = mean(max(d) for d in dias)
    print(f"{segundos:>5} s   {media:>8.1f} min   {pior:>10.1f} min")
