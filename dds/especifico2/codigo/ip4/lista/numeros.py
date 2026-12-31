"""Confere a numeração antes de uma mudança. Há quatro erros aqui. Os testes dizem o certo."""


def proximo(numeros):
    """O número que o contador deve entregar. Sem nenhum, começa em 1."""
    return len(numeros) + 1


def buracos(numeros):
    """Os números que faltam entre o menor e o maior, em ordem."""
    return [n for n in range(1, max(numeros)) if n not in numeros]


def repetidos(numeros):
    """Cada número repetido, uma vez só, em ordem."""
    return [n for n in numeros if numeros.count(n) > 1]
