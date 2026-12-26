from pytest import approx

from buracos import buracos
from desgaste import dias
from disponivel import disponibilidade, parado_no_ano
from volta import pior_segundo


def test_volta():
    assert pior_segundo([5] * 1000) == 1000 and pior_segundo([5, 7, 5, 9, 7, 5]) == 3 and pior_segundo([]) == 0


def test_disponibilidade():
    assert disponibilidade(99, 1) == approx(0.99) and disponibilidade(720, 0.5) == approx(0.9993, abs=1e-4)


def test_parado_no_ano():
    assert parado_no_ano(0.99) == 87.6 and parado_no_ano(1) == 0


def test_desgaste():
    assert dias(17280, 100000) == 5 and dias(17280, 100000, 100) == 578 and dias(2, 100000) == 50000


def test_buracos():
    assert buracos([0, 5, 10, 31, 36, 42], 5) == [(10, 31)] and buracos([0, 7], 5) == [] and buracos([], 5) == []
