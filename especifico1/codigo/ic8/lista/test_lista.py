import pytest
from controle import fora_do_normal
from etiqueta import ler_etiqueta
from paradas import paradas
from unidades import padronizar


def test_unidades():
    assert padronizar(212, "°F") == (100.0, "°C") and padronizar(300, "K") == (26.9, "°C")
    assert padronizar(100, "psi") == (6.9, "bar") and padronizar(7, "bar") == (7, "bar")


def test_unidade_estranha():
    with pytest.raises(ValueError):
        padronizar(10, "colheres")


def test_paradas():
    assert paradas([(0, 1), (100, 0), (110, 1), (200, 0), (260, 1), (400, 0)], 480) == [(200, 60), (400, 80)]


def test_controle():
    assert fora_do_normal([430, 432, 428, 431, 429], [430, 434, 437, 424]) == [437, 424]


def test_etiqueta():
    assert ler_etiqueta("PINT-L2-ESTUFA-007") == {"setor": "PINT", "linha": 2, "maquina": "ESTUFA", "numero": 7}


def test_etiqueta_fora_do_padrao():
    for ruim in ("PINT-2-ESTUFA-007", "PINT-L2-ESTUFA", "pint-L2-ESTUFA-007", "PINT-L2-ESTUFA-7", ""):
        with pytest.raises(ValueError):
            ler_etiqueta(ruim)
