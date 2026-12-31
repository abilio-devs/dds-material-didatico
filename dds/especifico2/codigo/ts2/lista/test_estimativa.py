import pytest

from estimativa import dias, prever, total


def test_peso_quatro_no_mais_provavel():
    assert prever(6, 9, 18) == 10


def test_ordem_trocada_e_recusada():
    with pytest.raises(ValueError):
        prever(6, 20, 18)


def test_total_soma_as_previsoes():
    assert total([(6, 9, 18), (10, 10, 10)]) == 20


def test_dia_comecado_conta():
    assert dias(121, 40) == 4


def test_dia_exato_nao_ganha_mais_um():
    assert dias(120, 40) == 3
