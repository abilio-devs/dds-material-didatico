"""Exercício 7: o autorama avisa a cada batida. Junte as que vieram perto."""


def juntar(segundos, janela):
    """segundos: quando cada aviso chegou, em ordem. Um aviso entra no grupo se veio até `janela` segundos depois do ANTERIOR.

    Devolve [(começo, quantos)] de cada grupo.
    """
    return [(s, 1) for s in segundos]
