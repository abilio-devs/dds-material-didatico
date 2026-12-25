"""Casos do percentual_dentro."""
from tempos import percentual_dentro


def test_o_limite_conta_como_dentro():
    assert percentual_dentro([1.0, 2.0], 2.0) == 100


def test_metade_fora():
    assert percentual_dentro([1.0, 1.5, 2.1, 3.0], 2.0) == 50
