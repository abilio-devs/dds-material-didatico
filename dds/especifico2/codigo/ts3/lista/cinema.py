"""O preço do ingresso, a partir da tabela de decisão."""


def preco(idade, estudante, quarta):
    """Inteira: R$ 30. Meia: R$ 15, para menores de 12, a partir de 60 ou estudante.

    Na quarta, todos pagam R$ 12. Menores de 3 não pagam nunca.
    """
    if quarta:
        return 12
    if idade < 3:
        return 0
    if idade <= 12 or idade > 60 or estudante:
        return 15
    return 30
