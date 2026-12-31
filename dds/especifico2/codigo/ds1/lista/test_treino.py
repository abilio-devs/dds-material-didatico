"""Confere o exercício 17 da Lista. Crie as funções em previsao.py."""
import pytest

previsao = pytest.importorskip("previsao", reason="crie o arquivo previsao.py")


def registro(previstas, reais):
    return {"horas_previstas": previstas, "horas_reais": reais}


@pytest.mark.parametrize("registros, esperado", [
    ([registro(10, 16), registro(8, 10)], 1.44),   # 26 / 18, e não a média de 1,6 e 1,25
    ([registro(10, 10)], 1.0),
    ([registro(10, 12), registro(8, None)], 1.2),  # o ciclo que não acabou fica de fora
    ([], 1.0),                                     # sem história, não há desconto a fazer
])
def test_fator(registros, esperado):
    assert previsao.fator(registros) == esperado


@pytest.mark.parametrize("restante, ultimos, esperado", [
    (40, [8, 10, 5], (4, 8)),      # no melhor ritmo, 4 semanas; no pior, 8
    (41, [8, 10, 5], (5, 9)),      # meia semana também é uma semana
    (0, [8, 10, 5], (0, 0)),
    (20, [10, 0], (2, None)),      # num ciclo parado, não há como prometer o pior caso
])
def test_semanas(restante, ultimos, esperado):
    assert previsao.semanas(restante, ultimos) == esperado
