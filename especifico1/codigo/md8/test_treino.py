"""Confere os exercícios 16 e 17 da Lista. Crie as funções em dossie_treino.py."""
from datetime import date

import pytest

treino = pytest.importorskip("dossie_treino", reason="crie o arquivo dossie_treino.py")

# massa -> molho -> montar -> assar; mesa não depende de ninguém
DEPENDE = {"massa": [], "molho": ["massa"], "montar": ["massa", "molho"],
           "assar": ["montar"], "mesa": []}


@pytest.mark.parametrize("atrasou, esperado", [
    ("assar", []),
    ("montar", ["assar"]),
    ("massa", ["assar", "molho", "montar"]),   # quem espera por quem espera também atrasa
    ("mesa", []),
])
def test_ex16_atrasa_junto(atrasou, esperado):
    assert sorted(treino.atrasa_junto(DEPENDE, atrasou)) == esperado


def registro(codigo, dia, guardar):
    return {"codigo": codigo, "ultimo_uso": date(2027, 5, dia), "guardar_dias": guardar}


@pytest.mark.parametrize("registros, esperado", [
    ([registro("A1", 1, 10)], ["A1"]),
    ([registro("A1", 11, 10)], []),            # hoje é o último dia: ainda guarda
    ([registro("A1", 10, 10)], ["A1"]),        # passou um dia
    ([registro("A1", 1, 10), registro("B2", 20, 10), registro("C3", 1, 30)], ["A1"]),
])
def test_ex17_para_apagar(registros, esperado):
    assert treino.para_apagar(registros, date(2027, 5, 21)) == esperado
