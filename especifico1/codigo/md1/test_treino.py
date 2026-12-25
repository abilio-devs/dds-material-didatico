"""Confere os exercícios 16 e 17 da Lista. Crie as funções em regras_treino.py."""
import pytest

treino = pytest.importorskip("regras_treino", reason="crie o arquivo regras_treino.py")


@pytest.mark.parametrize("minutos, socio, esperado", [
    (60, False, 60),
    (70, False, 60),    # ainda dentro da tolerância
    (71, False, 120),
    (5, False, 60),     # o mínimo é uma hora
    (131, True, 90),    # três horas, pela metade
])
def test_ex16_valor_da_quadra(minutos, socio, esperado):
    assert treino.valor_da_quadra(minutos, socio) == esperado


@pytest.mark.parametrize("tipos, esperado", [
    (["ação", "restrição", "ação"], ["decisão", "cálculo"]),
    (["cálculo", "ação", "decisão", "restrição"], []),
    ([], ["restrição", "decisão", "cálculo", "ação"]),
])
def test_ex17_tipos_que_faltam(tipos, esperado):
    assert treino.tipos_que_faltam([{"tipo": tipo} for tipo in tipos]) == esperado
