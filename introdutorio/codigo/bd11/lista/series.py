"""Lista de prática do BD11, exercício 14: funções de série temporal, em Python puro.

Complete as três funções e rode:  pytest lista
Cada leitura é um dicionário com, pelo menos, "t_s" (int) e "ventilador" (True ou False),
como as que o etl_leituras.py devolve. As leituras podem chegar fora de ordem.
"""
INTERVALO = 5  # segundos entre duas leituras da estação


def lacunas(leituras):
    """Os buracos da série: a lista de pares (t_s antes, t_s depois) em que a distância entre
    duas leituras seguidas passa de 5 s, em ordem de t_s.
    Ex.: t_s 0, 5, 15, 20, 35 -> [(5, 15), (20, 35)]."""
    raise NotImplementedError  # apague esta linha e escreva o seu código


def tempo_ligado(leituras):
    """Os trechos com o ventilador ligado: a lista de pares (primeiro t_s, último t_s) de
    cada sequência de leituras seguidas com ventilador True, em ordem.
    Ex.: ventilador 0, 1, 1, 0, 1 nos t_s 0, 5, 10, 15, 20 -> [(5, 10), (20, 20)]."""
    raise NotImplementedError  # apague esta linha e escreva o seu código


def media_movel(valores, janela):
    """A média de cada grupo de `janela` valores seguidos, com 2 casas (round).
    Ex.: media_movel([1, 2, 3, 4], 2) -> [1.5, 2.5, 3.5].
    Janela menor que 1 ou maior que a lista: ValueError."""
    raise NotImplementedError  # apague esta linha e escreva o seu código
