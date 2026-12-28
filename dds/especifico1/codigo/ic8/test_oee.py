from oee import oee, tempo_em

TURNO = [(0, 1), (100, 0), (130, 1), (400, 2), (460, 1)]    # 1 produzindo, 0 parada, 2 alarme


def test_tempo_produzindo():
    assert tempo_em(TURNO, 1, 600) == 100 + 270 + 140


def test_tempo_parada_e_alarme():
    assert (tempo_em(TURNO, 0, 600), tempo_em(TURNO, 2, 600)) == (30, 60)


def test_sem_registro():
    assert tempo_em([], 1, 600) == 0


def test_oee():
    assert oee(600, 510, 3, 150, 6) == (0.85, 0.882, 0.96, 0.72)


def test_oee_sem_producao():
    assert oee(600, 0, 3, 0, 0) == (0.0, 0.0, 0.0, 0.0)
