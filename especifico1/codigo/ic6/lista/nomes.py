"""Exercício 16: a mapoteca guarda por um tempo a resposta do DNS, para não perguntar toda hora."""


def procurar(nome, agora, guardados, perguntar):
    """guardados: {nome: (ip, vale_ate)}. perguntar(nome) devolve (ip, segundos de validade)."""
    return perguntar(nome)[0]
