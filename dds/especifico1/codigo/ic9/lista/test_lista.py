from pytest import approx

from carga import aguenta
from ciclo import gargalo, por_hora
from palete import lugar
from repete import repetibilidade


def test_carga():
    tabela = [(200, 5), (400, 3), (500, 1.5)]
    assert [aguenta(d, tabela) for d in (100, 200, 201, 500, 501)] == [5, 5, 3, 1.5, 0]


def test_por_hora():
    assert por_hora([2.5, 0.3, 4, 0.3]) == 507 and por_hora([2.5, 0.3, 4, 0.3], 0.8) == 405


def test_gargalo():
    assert gargalo({"pegar": 1.2, "fechar": 3.4, "largar": 0.9}) == "fechar"


def test_repetibilidade():
    assert repetibilidade([(10, 10), (10.02, 10), (9.98, 10), (10, 10.05), (10, 9.95)]) == approx(0.05, abs=0.001)


def test_palete():
    lugares = [lugar(n, 3, 2, (100, 80, 50)) for n in (0, 2, 3, 5, 6)]
    assert lugares == [(0, 0, 0), (200, 0, 0), (0, 80, 0), (200, 80, 0), (0, 0, 50)]
    assert lugar(4, 3, 2, (100, 80, 50), (10, 20, 30)) == (110, 100, 30)
