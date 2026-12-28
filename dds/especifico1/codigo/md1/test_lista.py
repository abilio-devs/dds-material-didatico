"""Confere os exercícios 6 e 7 da Lista. Crie as funções em regras_lista.py."""
import pytest

lista = pytest.importorskip("regras_lista", reason="crie o arquivo regras_lista.py")


@pytest.mark.parametrize("prazo, horas_aberto, tem_tecnico, esperado", [
    (24, 11, False, False),
    (24, 12, False, True),    # completou a metade: avisa
    (24, 20, True, False),    # alguém já assumiu
    (2, 1, False, True),
    (120, 59, False, False),
])
def test_ex06_precisa_avisar(prazo, horas_aberto, tem_tecnico, esperado):
    assert lista.precisa_avisar(prazo, horas_aberto, tem_tecnico) is esperado


@pytest.mark.parametrize("resposta, horas_sem_resposta, esperado", [
    ("sim", 1, "fechado"),
    ("não", 1, "aberto"),
    ("", 47, "aguardando"),
    ("", 48, "fechado"),
    ("não", 60, "aberto"),    # respondeu que não: o tempo não fecha o chamado
])
def test_ex07_situacao_do_resolvido(resposta, horas_sem_resposta, esperado):
    assert lista.situacao_do_resolvido(resposta, horas_sem_resposta) == esperado
