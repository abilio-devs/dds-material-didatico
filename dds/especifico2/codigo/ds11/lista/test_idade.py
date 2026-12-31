from datetime import datetime

from idade import idade

AGORA = datetime(2027, 11, 9, 14, 30)


def test_menos_de_um_minuto():
    assert idade(datetime(2027, 11, 9, 14, 29, 30), AGORA) == "agora há pouco"


def test_minutos_com_singular_e_plural():
    assert idade(datetime(2027, 11, 9, 14, 29), AGORA) == "há 1 minuto"
    assert idade(datetime(2027, 11, 9, 13, 31), AGORA) == "há 59 minutos"


def test_horas_no_mesmo_dia():
    assert idade(datetime(2027, 11, 9, 13, 30), AGORA) == "há 1 hora"
    assert idade(datetime(2027, 11, 9, 0, 10), AGORA) == "há 14 horas"


def test_de_outro_dia_mostra_a_data():
    assert idade(datetime(2027, 11, 8, 23, 50), AGORA) == "de 08/11, 23:50"
