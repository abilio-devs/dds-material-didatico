"""Confere os exercícios 6 e 7 da Lista. Crie as funções em vida_lista.py."""
import pytest

lista = pytest.importorskip("vida_lista", reason="crie o arquivo vida_lista.py")

PEDIDO = [
    {"de": "recebido", "evento": "preparar", "para": "em preparo"},
    {"de": "em preparo", "evento": "enviar", "para": "a caminho"},
    {"de": "a caminho", "evento": "entregar", "para": "entregue"},
    {"de": "recebido", "evento": "cancelar", "para": "cancelado"},
    {"de": "em preparo", "evento": "cancelar", "para": "cancelado"},
]


@pytest.mark.parametrize("estado, evento, esperado", [
    ("recebido", "preparar", "em preparo"),
    ("em preparo", "cancelar", "cancelado"),
    ("a caminho", "cancelar", None),       # não há seta
    ("entregue", "preparar", None),
])
def test_ex06_proximo(estado, evento, esperado):
    assert lista.proximo(estado, evento, PEDIDO) == esperado


@pytest.mark.parametrize("transicoes, esperado", [
    (PEDIDO, ["cancelado", "entregue"]),
    (PEDIDO[:2], ["a caminho"]),
    ([], []),
])
def test_ex07_sem_saida(transicoes, esperado):
    assert sorted(lista.sem_saida(transicoes)) == esperado
