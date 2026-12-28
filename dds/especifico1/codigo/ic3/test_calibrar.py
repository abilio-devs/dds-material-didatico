from calibrar import calibrar, corrigir, erro_medio, espalhamento
from pytest import approx


def test_erro_a_mais_e_positivo():
    assert erro_medio([21, 22, 23], [20, 20, 20]) == approx(2)


def test_erro_a_menos_e_negativo():
    assert erro_medio([18, 19], [20, 20]) == approx(-1.5)


def test_erros_opostos_se_anulam():
    assert erro_medio([18, 22], [20, 20]) == approx(0)


def test_espalhamento():
    assert espalhamento([20.1, 19.5, 20.4]) == approx(0.9)


def test_calibrar_acerta_os_dois_pontos():
    a, b = calibrar(10, 8, 30, 32)
    assert corrigir(10, a, b) == approx(8)
    assert corrigir(30, a, b) == approx(32)


def test_calibrar_so_deslocado():
    a, b = calibrar(11, 10, 31, 30)
    assert (a, b) == (approx(1), approx(-1))
