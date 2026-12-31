"""Qual é a melhor hora para trocar? `uso` tem 24 números: as pessoas usando em cada hora do dia."""
import pytest

from janela import melhor_janela

ESCOLA = [0, 0, 0, 0, 0, 1, 9, 60, 80, 75, 70, 40, 20, 65, 70, 60, 30, 12, 35, 40, 38, 25, 6, 2]


def test_uma_hora_vazia():
    uso = [5] * 24
    uso[14] = 1
    assert melhor_janela(uso, 1) == 14


def test_o_que_conta_e_a_soma_das_horas_seguidas():
    uso = [9] * 24
    uso[3] = 0
    uso[10] = uso[11] = 2
    assert melhor_janela(uso, 2) == 10


def test_no_empate_ganha_a_mais_cedo():
    assert melhor_janela(ESCOLA, 3) == 0


def test_a_janela_pode_passar_da_meia_noite():
    uso = [9] * 24
    uso[23] = uso[0] = 0
    assert melhor_janela(uso, 2) == 23


def test_dentro_do_horario_de_quem_vai_trabalhar():
    assert melhor_janela(ESCOLA, 2, das=7, ate=22) == 16


def test_janela_que_nao_cabe():
    with pytest.raises(ValueError):
        melhor_janela(ESCOLA, 5, das=18, ate=21)
