"""Quem vê o quê na academia do bairro. Três defeitos moram aqui."""


def pode_ver_ficha(quem, ficha):
    if quem["papel"] == "aluno":
        return quem["nome"] == ficha["nome"]
    return True


def mostrar(quem, ficha):
    if not pode_ver_ficha(quem, ficha):
        return None
    return ficha
