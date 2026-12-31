from datetime import date

from manutencao import calendario, horas_por_mes, proxima, situacao

HOJE = date(2027, 9, 1)


def tarefa(nome="ronda", cada=7, ultima="2027-08-30", minutos=15):
    return {"tarefa": nome, "a_cada_dias": str(cada), "ultima": ultima, "minutos": str(minutos)}


def test_ja_passou():
    assert situacao("2027-08-31", HOJE) == "vencido"


def test_no_ultimo_dia_ainda_vale():
    assert situacao("2027-09-01", HOJE) == "planejar"


def test_longe_e_perto():
    assert situacao("2033-09-30", HOJE) == "em dia"
    assert situacao("2028-02-28", HOJE) == "planejar"


def test_sem_data_nao_e_em_dia():
    assert situacao("", HOJE) == "sem data"


def test_a_proxima():
    assert proxima(tarefa(), HOJE) == date(2027, 9, 6)


def test_nunca_feita_ou_atrasada_e_hoje():
    assert proxima(tarefa(ultima=""), HOJE) == HOJE
    assert proxima(tarefa(ultima="2027-01-10"), HOJE) == HOJE


def test_a_semanal_se_repete():
    assert calendario([tarefa()], HOJE, 14) == [(date(2027, 9, 6), "ronda"), (date(2027, 9, 13), "ronda")]


def test_a_agenda_vem_em_ordem():
    nomes = [nome for _, nome in calendario([tarefa(), tarefa("cópia", 30, "2027-08-03")], HOJE, 10)]
    assert nomes == ["cópia", "ronda"]


def test_as_horas_do_mes():
    assert horas_por_mes([tarefa(cada=10, minutos=20), tarefa(cada=30, minutos=30)]) == 1.5
