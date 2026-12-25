"""Confere os exercícios 16 e 17 da Lista. Crie as funções em telas_treino.py."""
import pytest

treino = pytest.importorskip("telas_treino", reason="crie o arquivo telas_treino.py")


@pytest.mark.parametrize("fundo, esperado", [
    ("#FFFFFF", "#000000"),
    ("#154193", "#FFFFFF"),
    ("#F59E0B", "#000000"),    # laranja pede letra escura
    ("#1F8A4C", "#000000"),    # quase empate: só a conta decide
])
def test_ex16_melhor_texto(fundo, esperado):
    assert treino.melhor_texto(fundo) == esperado


NOTAS = [
    {"pessoa": "P1", "problema": "não viu o botão", "gravidade": 3},
    {"pessoa": "P2", "problema": "não viu o botão", "gravidade": 3},
    {"pessoa": "P2", "problema": "não viu o botão", "gravidade": 3},   # a mesma pessoa
    {"pessoa": "P1", "problema": "achou a letra feia", "gravidade": 1},
    {"pessoa": "P3", "problema": "achou a letra feia", "gravidade": 1},
    {"pessoa": "P4", "problema": "achou a letra feia", "gravidade": 1},
    {"pessoa": "P5", "problema": "apagou o texto sem querer", "gravidade": 3},
]


@pytest.mark.parametrize("quantos, esperado", [
    (1, ["não viu o botão"]),
    (3, ["não viu o botão", "achou a letra feia", "apagou o texto sem querer"]),
    (0, []),
])
def test_ex17_primeiros_consertos(quantos, esperado):
    assert treino.primeiros_consertos(NOTAS, quantos) == esperado


def test_ex17_lista_vazia():
    assert treino.primeiros_consertos([], 3) == []
