from diario import atrasos, esquecidas, maior_atraso, sem_sistema

PLANO = {"A": 5, "B": 10, "C": 15, "D": 5}
REAL = {"A": (0, 5), "B": (5, 25), "C": (25, 43)}


def test_so_conta_quem_passou_do_combinado():
    assert atrasos(PLANO, REAL) == {"B": 10, "C": 3}


def test_quem_acabou_antes_nao_atrasou():
    assert atrasos({"A": 5}, {"A": (0, 3)}) == {}


def test_a_etapa_que_ninguem_anotou():
    assert esquecidas(PLANO, REAL) == ["D"]


def test_o_tempo_sem_sistema():
    assert sem_sistema(REAL, "A", "C") == 38


def test_a_que_mais_atrasou():
    assert maior_atraso(PLANO, REAL) == "B"


def test_noite_perfeita():
    assert maior_atraso({"A": 5}, {"A": (0, 5)}) is None
