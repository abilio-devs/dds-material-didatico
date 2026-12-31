from datetime import date

from diario import dias_sem_ronda, parte_corretiva, por_tipo, repetidas


def linha(dia, tipo, peca, minutos):
    return {"dia": date(2027, 9, dia), "tipo": tipo, "peca": peca, "minutos": minutos}


DIARIO = [linha(1, "preventiva", "ronda", 15), linha(2, "corretiva", "aviso", 40), linha(8, "preventiva", "ronda", 15),
          linha(9, "corretiva", "aviso", 30), linha(10, "perfectiva", "fila", 60), linha(13, "corretiva", "aviso", 20),
          linha(14, "corretiva", "fila", 20), linha(14, "perfectiva", "fila", 0), linha(14, "adaptativa", "fila", 0)]


def test_os_minutos_de_cada_tipo():
    assert por_tipo(DIARIO) == {"preventiva": 30, "corretiva": 110, "perfectiva": 60, "adaptativa": 0}


def test_quanto_foi_conserto():
    assert parte_corretiva(DIARIO) == 55


def test_diario_vazio():
    assert parte_corretiva([]) == 0
    assert dias_sem_ronda([], date(2027, 9, 15)) is None


def test_tres_vezes_ja_e_repetida():
    assert "aviso" in repetidas(DIARIO)


def test_melhoria_nao_e_conserto():
    assert "fila" not in repetidas(DIARIO)


def test_desde_a_ultima_ronda():
    assert dias_sem_ronda(DIARIO, date(2027, 9, 15)) == 7
