"""Confere os exercícios 16 e 17 da Lista. Crie as funções em casos_treino.py."""
import pytest

treino = pytest.importorskip("casos_treino", reason="crie o arquivo casos_treino.py")

CASOS = [
    {"id": "UC01", "nome": "Devolver livro", "atores": ["Leitor", "Bibliotecária"]},
    {"id": "UC02", "nome": "Renovar empréstimo", "atores": ["Leitor"], "inclui": ["UC03"]},
    {"id": "UC03", "nome": "Verificar pendências"},
    {"id": "UC04", "nome": "Cobrar multa",
     "estende": {"caso": "UC01", "condicao": "devolveu com atraso"}},
]


def test_ex16_atores():
    assert treino.frases(CASOS[:1]) == ["Leitor participa de Devolver livro",
                                        "Bibliotecária participa de Devolver livro"]


def test_ex16_include_usa_o_nome():
    assert "Renovar empréstimo inclui Verificar pendências" in treino.frases(CASOS)


def test_ex16_todas_as_ligacoes():
    frases = treino.frases(CASOS)
    assert "Cobrar multa estende Devolver livro quando devolveu com atraso" in frases
    assert len(frases) == 5


@pytest.mark.parametrize("passos, esperado", [
    (["O leitor escolhe o livro.", "O sistema confere as pendências."], []),
    (["Escolhe-se o livro.", "A bibliotecária entrega.", "Fim."], [1, 3]),
    (["O sistema mostra a lista.", "O leitorado aprova."], [2]),   # não é o Leitor
])
def test_ex17_passos_sem_dono(passos, esperado):
    assert treino.passos_sem_dono(passos, ["Leitor", "Bibliotecária"]) == esperado
