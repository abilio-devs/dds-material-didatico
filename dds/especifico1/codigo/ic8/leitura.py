"""Decide o que vale uma medida que chegou da máquina."""


def avaliar(valor, boa, idade_s, faixa, validade_s=10):
    """Devolve "sem medida", "velha", "impossivel" ou "boa", nesta ordem de importância.

    boa: o que a máquina diz da própria medida. faixa: (menor, maior), do EURange, com os limites valendo.
    """
    return "boa"


def registrar(ultimo, novo, faixa_morta, segundos, maximo=60):
    """Vale a pena gravar? Sim se é a primeira, se mudou faixa_morta ou mais, ou se faz `maximo` segundos.

    None é "sem medida": passar de um valor para None, ou voltar, também é mudança.
    """
    return True
