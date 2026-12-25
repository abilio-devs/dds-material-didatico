"""Testes das regras. Rode com: python -m pytest"""
import pytest

from regras import atrasado, classificar


def test_sala_inteira_e_alta():
    assert classificar(True, False) == "alta"


def test_impede_alguem_e_media():
    assert classificar(False, True) == "média"


def test_o_resto_e_baixa():
    assert classificar(False, False) == "baixa"


@pytest.mark.parametrize("prioridade, horas, esperado", [
    ("alta", 2, False),      # exatamente no prazo: ainda não atrasou
    ("alta", 3, True),
    ("média", 24, False),
    ("média", 25, True),
    ("baixa", 121, True),
])
def test_atrasado(prioridade, horas, esperado):
    assert atrasado(prioridade, horas) is esperado
