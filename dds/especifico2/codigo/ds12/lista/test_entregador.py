"""Rode com: python -m pytest test_entregador.py"""
import pytest

from entregador import Recusado, SemResposta, enviar_com_calma


def cozinha(*respostas):
    fila = iter(respostas)
    return lambda: next(fila)


def test_de_primeira_nao_espera():
    esperas = []
    assert enviar_com_calma(cozinha(201), esperas.append) == 201
    assert esperas == []


def test_volta_a_tentar_depois_de_uma_queda():
    assert enviar_com_calma(cozinha(None, 503, 201), lambda s: None) == 201


def test_cada_espera_e_o_dobro_da_anterior():
    esperas = []
    enviar_com_calma(cozinha(None, None, None, 201), esperas.append)
    assert esperas == [1, 2, 4]


def test_nao_insiste_no_que_foi_recusado():
    with pytest.raises(Recusado):
        enviar_com_calma(cozinha(400), lambda s: None)


def test_quando_desiste_faz_barulho():
    esperas = []
    with pytest.raises(SemResposta):
        enviar_com_calma(cozinha(None, None, None), esperas.append, tentativas=3)
    assert esperas == [1, 2]        # depois da última, esperar para quê?
