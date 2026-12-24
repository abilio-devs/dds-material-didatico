"""Testes do exercício 15 (Lista do BD10). Rode na pasta do capítulo: pytest lista"""
from datetime import datetime
from pathlib import Path

import mongomock
import pytest
from bson import json_util

from consultas_mongo import contar_por_status, fila, registrar_andamento

DADOS = Path(__file__).resolve().parent.parent / "dados" / "chamados.json"
AGORA = datetime(2026, 12, 21, 12, 0)


@pytest.fixture
def chamados():
    colecao = mongomock.MongoClient().helpdesk.chamados
    colecao.insert_many(json_util.loads(DADOS.read_text(encoding="utf-8")))
    return colecao


def test_fila_tem_os_17(chamados):
    assert len(fila(chamados)) == 17


def test_fila_comeca_pelas_altas_mais_antigas(chamados):
    assert fila(chamados)[:4] == [63, 74, 78, 80]


def test_fila_termina_na_baixa_mais_nova(chamados):
    assert fila(chamados)[-1] == 75


def test_contar_por_status(chamados):
    assert contar_por_status(chamados) == {"fechado": 63, "em atendimento": 9, "aberto": 8}


def test_andamento_em_chamado_sem_andamento(chamados):
    assert registrar_andamento(chamados, 80, "Fonte trocada", AGORA) == 1
    chamado = chamados.find_one({"numero": 80})
    assert chamado["andamentos"] == [{"sequencia": 1, "data_hora": AGORA, "texto": "Fonte trocada"}]


def test_andamento_continua_a_sequencia(chamados):
    assert registrar_andamento(chamados, 4, "  Conferido de novo  ", AGORA) == 3
    assert chamados.find_one({"numero": 4})["andamentos"][-1]["texto"] == "Conferido de novo"


def test_andamento_inicia_o_atendimento(chamados):
    registrar_andamento(chamados, 80, "Fonte trocada", AGORA)
    assert chamados.find_one({"numero": 80})["status"] == "em atendimento"


def test_andamento_nao_reabre_fechado(chamados):
    registrar_andamento(chamados, 4, "Visita de rotina", AGORA)
    assert chamados.find_one({"numero": 4})["status"] == "fechado"


def test_chamado_que_nao_existe(chamados):
    with pytest.raises(ValueError):
        registrar_andamento(chamados, 999, "Teste", AGORA)


def test_texto_vazio(chamados):
    with pytest.raises(ValueError):
        registrar_andamento(chamados, 80, "   ", AGORA)
    assert chamados.find_one({"numero": 80})["andamentos"] == []
