"""Exercício 6: o robô que monta relógios de parede. A carga que ele aguenta cai quando o braço estica."""


def aguenta(distancia_mm, tabela):
    """tabela: pares (distância máxima, carga em kg), em ordem crescente. Devolve a carga nessa distância; além da última, 0."""
    return tabela[0][1]
