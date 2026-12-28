"""Confere os exercícios 6 e 7 da Lista. Crie as funções em casos_lista.py."""
import pytest

lista = pytest.importorskip("casos_lista", reason="crie o arquivo casos_lista.py")

CASOS = [
    {"id": "UC01", "nome": "Emprestar livro", "atores": ["Leitor", "Bibliotecária"],
     "requisitos": ["RF01"], "inclui": ["UC03"]},
    {"id": "UC02", "nome": "Renovar empréstimo", "atores": ["Leitor"],
     "requisitos": ["RF02"], "inclui": ["UC03"]},
    {"id": "UC03", "nome": "Verificar pendências", "requisitos": ["RF03"]},
]


@pytest.mark.parametrize("ator, esperado", [
    ("Leitor", ["Emprestar livro", "Renovar empréstimo"]),
    ("Bibliotecária", ["Emprestar livro"]),
    ("Relógio", []),
])
def test_ex06_casos_do_ator(ator, esperado):
    assert lista.casos_do_ator(ator, CASOS) == esperado


@pytest.mark.parametrize("requisito, esperado", [
    ("RF01", ["UC01"]),
    ("RF03", ["UC01", "UC02", "UC03"]),   # quem inclui também sente a mudança
    ("RF09", []),
])
def test_ex07_afetados(requisito, esperado):
    assert sorted(lista.afetados(requisito, CASOS)) == esperado
