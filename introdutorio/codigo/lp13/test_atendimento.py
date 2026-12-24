from collections import deque

from atendimento import atender, desfazer


def nova_fila():
    return deque([{"numero": 1}, {"numero": 2}, {"numero": 3}])


def test_atende_por_ordem_de_chegada():
    fila = nova_fila()
    historico = []
    assert atender(fila, historico)["numero"] == 1
    assert atender(fila, historico)["numero"] == 2


def test_atender_fila_vazia():
    assert atender(deque(), []) is None


def test_desfazer_volta_para_o_comeco():
    fila = nova_fila()
    historico = []
    atender(fila, historico)
    atender(fila, historico)
    assert desfazer(fila, historico)["numero"] == 2
    assert [c["numero"] for c in fila] == [2, 3]


def test_desfazer_duas_vezes_volta_na_ordem_certa():
    fila = nova_fila()
    historico = []
    atender(fila, historico)
    atender(fila, historico)
    desfazer(fila, historico)
    desfazer(fila, historico)
    assert [c["numero"] for c in fila] == [1, 2, 3]


def test_desfazer_sem_historico():
    assert desfazer(nova_fila(), []) is None
