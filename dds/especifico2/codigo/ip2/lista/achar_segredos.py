"""Procura senhas escritas em arquivos. Há quatro erros aqui. Os testes dizem o certo."""
import re

SUSPEITA = re.compile(r"(senha|password|token)\s*=\s*(\S+)")


def linhas_suspeitas(texto):
    """Os números das linhas, a partir de 1, que parecem ter um segredo de verdade."""
    achadas = []
    for numero, linha in enumerate(texto.split("\n")):
        encontro = SUSPEITA.match(linha)
        if encontro and encontro.group(1) != "":
            achadas.append(numero)
    return achadas
