"""O preço de um estacionamento. Os testes estão verdes, e o programa está errado."""


def preco(minutos, mensalista=False):
    """Até 15 minutos, inclusive, é grátis. Depois, R$ 5 por hora começada. O dia custa no máximo R$ 30.

    Mensalista não paga.
    """
    if minutos < 15:
        return 0
    horas = minutos // 60 + 1
    return horas * 5
