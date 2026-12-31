"""Acha os assuntos que voltaram na mesma sala em poucos dias. Tem 4 erros."""
from datetime import date


def dias_entre(a, b):
    return date.fromisoformat(b).day - date.fromisoformat(a).day


def voltaram(chamados, prazo=7):
    """chamados = [(data, sala, assunto)], em qualquer ordem.
    Devolve {(sala, assunto): quantas vezes voltou em até prazo dias}."""
    ultima, voltas = {}, {}
    for quando, sala, assunto in chamados:
        chave = assunto
        if chave in ultima and dias_entre(ultima[chave], quando) < prazo:
            voltas[chave] = voltas.get(chave, 0) + 1
        ultima[chave] = quando
    return voltas
