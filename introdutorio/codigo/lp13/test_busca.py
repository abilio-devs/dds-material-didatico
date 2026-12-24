from busca import (
    busca_binaria,
    buscar_por_numero,
    buscar_por_sala,
    ordenar_por_prazo,
)

FILA = [
    {"numero": 1, "descricao": "Mouse falhando", "sala": "105", "prazo": 120},
    {"numero": 2, "descricao": "Rede caiu", "sala": "204", "prazo": 2},
    {"numero": 3, "descricao": "Senha do portal", "sala": "204", "prazo": 24},
]


def test_buscar_numero_que_existe():
    assert buscar_por_numero(FILA, 2)["descricao"] == "Rede caiu"


def test_buscar_numero_que_nao_existe():
    assert buscar_por_numero(FILA, 99) is None


def test_buscar_por_sala():
    assert len(buscar_por_sala(FILA, "204")) == 2
    assert buscar_por_sala(FILA, "301") == []


def test_busca_binaria():
    numeros = [3, 8, 15, 21, 37, 42, 56]
    assert busca_binaria(numeros, 37) == 4
    assert busca_binaria(numeros, 3) == 0
    assert busca_binaria(numeros, 10) == -1


def test_ordenar_por_prazo():
    ordenada = ordenar_por_prazo(FILA)
    assert [c["prazo"] for c in ordenada] == [2, 24, 120]


def test_ordenar_nao_muda_a_fila():
    ordenar_por_prazo(FILA)
    assert FILA[0]["numero"] == 1
