from pytest import approx
from farol import sem_repetidas
from postes import saltos
from remo import na_agua
from tartaruga import codificar, decodificar


def test_tartaruga_cabe_em_oito_bytes():
    assert len(codificar(-12.5714, -38.0057)) == 8


def test_tartaruga_volta_no_mesmo_lugar():
    assert decodificar(codificar(-12.57143, -38.00571)) == (approx(-12.57143), approx(-38.00571))


def test_remo_saiu_e_voltou():
    assert na_agua([(0, "A"), (60, "B"), (900, "A")]) == {"B"}


def test_remo_leitura_repetida():
    assert na_agua([(0, "A"), (2, "A"), (4, "A")]) == {"A"}


def test_postes_pula_os_do_meio():
    assert saltos([0, 30, 60, 90, 120], 60) == 2


def test_postes_buraco():
    assert saltos([0, 50, 200], 100) is None


def test_farol_tira_so_a_repetida():
    m = [("F1", 1, "ventania"), ("F1", 1, "ventania"), ("F2", 1, "ventania"), ("F1", 2, "calmo")]
    assert sem_repetidas(m) == [m[0], m[2], m[3]]
