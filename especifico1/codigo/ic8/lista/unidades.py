"""Exercício 6: a fábrica de gelatina tem máquinas de três países."""


def padronizar(valor, unidade):
    """Devolve (valor, unidade) em °C ou bar, com 1 casa. Aceita °C, °F, K, bar e psi. Unidade estranha: ValueError.

    °C = (°F - 32) * 5 / 9; °C = K - 273,15; 1 bar = 14,504 psi.
    """
    return valor, unidade
