"""Compara versões como números, e não como texto. Tem 4 erros."""


def partes(versao):
    """ "1.10.2" vira (1, 10, 2). O v da frente, se houver, não conta."""
    return tuple(versao.lstrip("v").split("."))


def mais_nova(a, b):
    return a if partes(a) < partes(b) else b


def tamanho_do_salto(de, para):
    """Diz que tipo de mudança é: "conserto", "novidade" ou "quebra". Igual devolve "nenhum"."""
    antes, depois = partes(de), partes(para)
    if antes == depois:
        return "nenhum"
    if antes[1] != depois[1]:
        return "novidade"
    if antes[0] != depois[0]:
        return "quebra"
    return "conserto"


def afetada(versao, desde, corrigida_em):
    """Um aviso vale da versão "desde" até antes da "corrigida_em"."""
    return partes(desde) <= partes(versao) <= partes(corrigida_em)
