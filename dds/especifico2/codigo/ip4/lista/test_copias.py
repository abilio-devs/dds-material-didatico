"""Quais cópias podem ser apagadas? Ficam as dos últimos 7 dias e a primeira de cada mês."""
from datetime import date

from copias import apagar

HOJE = date(2027, 5, 20)


def test_sem_copias():
    assert apagar([], HOJE) == []


def test_as_dos_ultimos_sete_dias_ficam():
    assert apagar([date(2027, 5, 1), date(2027, 5, 13), date(2027, 5, 20)], HOJE) == []


def test_a_do_oitavo_dia_sai():
    assert apagar([date(2027, 5, 1), date(2027, 5, 12), date(2027, 5, 20)], HOJE) == [date(2027, 5, 12)]


def test_fica_a_primeira_de_cada_mes_mesmo_que_nao_seja_dia_um():
    copias = [date(2027, 3, 4), date(2027, 3, 9), date(2027, 4, 2), date(2027, 4, 30), HOJE]
    assert apagar(copias, HOJE) == [date(2027, 3, 9), date(2027, 4, 30)]


def test_a_mais_nova_nunca_sai():
    assert apagar([date(2027, 2, 1), date(2027, 2, 20)], HOJE) == []


def test_a_ordem_de_entrada_nao_importa():
    assert apagar([date(2027, 5, 12), HOJE, date(2027, 5, 1), date(2027, 5, 11)], HOJE) == [date(2027, 5, 11), date(2027, 5, 12)]
