"""Confere os exercícios 16 e 17 da Lista. Crie as funções em requisitos_treino.py."""
import pytest

treino = pytest.importorskip("requisitos_treino", reason="crie o arquivo requisitos_treino.py")


@pytest.mark.parametrize("total, minimo, esperado", [
    (40, 95, 38),
    (20, 90, 18),
    (30, 95, 29),   # 28,5 não existe: precisa de 29
    (7, 100, 7),
])
def test_ex16_quantos_precisam(total, minimo, esperado):
    assert treino.quantos_precisam(total, minimo) == esperado


REQS = [
    {"id": "RF01", "categoria": "funcional", "criterios": [
        "Dado um livro livre, quando o leitor pede, então o sistema empresta.",
        "Dado um leitor com 3 livros, quando ele pede outro, então o sistema não empresta."]},
    {"id": "RF02", "categoria": "funcional", "criterios": [
        "Dado um livro emprestado, quando o leitor devolve, então o livro fica livre.",
        "Dado dois livros, quando o leitor devolve os dois, então os dois ficam livres."]},
    {"id": "RNF01", "categoria": "desempenho", "criterios": [
        "Dado 1000 livros, quando a busca roda 20 vezes, então 19 levam até 1 segundo."]},
]


def test_ex17_sem_caso_ruim():
    assert treino.sem_caso_ruim(REQS) == ["RF02"]


def test_ex17_lista_vazia():
    assert treino.sem_caso_ruim([]) == []
