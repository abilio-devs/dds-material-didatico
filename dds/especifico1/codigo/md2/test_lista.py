"""Confere os exercícios 6 e 7 da Lista. Crie as funções em requisitos_lista.py."""
import pytest

lista = pytest.importorskip("requisitos_lista", reason="crie o arquivo requisitos_lista.py")


@pytest.mark.parametrize("tempos, limite, minimo, esperado", [
    ([1.0, 1.5, 1.9, 2.0], 2.0, 95, True),
    ([1.0] * 19 + [5.0], 2.0, 95, True),    # exatamente 95%
    ([1.0] * 18 + [5.0] * 2, 2.0, 95, False),
    ([], 2.0, 95, False),                    # sem medição, nada está provado
])
def test_ex06_atende(tempos, limite, minimo, esperado):
    assert lista.atende(tempos, limite, minimo) is esperado


REQS = [
    {"id": "RF01", "origem": ["D6"]},
    {"id": "RF04", "origem": ["RN03", "D2"]},
    {"id": "RF05", "origem": ["RN03"]},
]


@pytest.mark.parametrize("regra, esperado", [
    ("RN03", ["RF04", "RF05"]),
    ("D6", ["RF01"]),
    ("RN04", []),
])
def test_ex07_afetados(regra, esperado):
    assert lista.afetados(regra, REQS) == esperado
