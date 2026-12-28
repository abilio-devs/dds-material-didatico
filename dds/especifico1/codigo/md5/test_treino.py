"""Confere os exercícios 16 e 17 da Lista. Crie as funções em vida_treino.py."""
import pytest

treino = pytest.importorskip("vida_treino", reason="crie o arquivo vida_treino.py")

CATRACA = [
    {"de": "travada", "evento": "pagar", "para": "liberada"},
    {"de": "liberada", "evento": "girar", "para": "travada"},
    {"de": "travada", "evento": "quebrar", "para": "em conserto"},
    {"de": "desligada", "evento": "ligar", "para": "travada"},
]


@pytest.mark.parametrize("eventos, esperado", [
    ([], ["travada"]),
    (["pagar", "girar"], ["travada", "liberada", "travada"]),
    (["pagar", "girar", "quebrar"], ["travada", "liberada", "travada", "em conserto"]),
])
def test_ex16_percorrer(eventos, esperado):
    assert treino.percorrer("travada", eventos, CATRACA) == esperado


def test_ex16_evento_impossivel():
    with pytest.raises(ValueError, match="girar"):
        treino.percorrer("travada", ["girar"], CATRACA)


@pytest.mark.parametrize("inicio, esperado", [
    ("travada", {"travada", "liberada", "em conserto"}),
    ("desligada", {"desligada", "travada", "liberada", "em conserto"}),
    ("em conserto", {"em conserto"}),
])
def test_ex17_alcancaveis(inicio, esperado):
    assert set(treino.alcancaveis(inicio, CATRACA)) == esperado


def test_ex17_ida_e_volta_nao_trava():
    volta = [{"de": "a", "evento": "ir", "para": "b"}, {"de": "b", "evento": "voltar", "para": "a"}]
    assert set(treino.alcancaveis("a", volta)) == {"a", "b"}
