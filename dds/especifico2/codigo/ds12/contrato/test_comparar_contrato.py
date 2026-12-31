"""Rode com: python -m pytest"""
import copy

import pytest

from comparar_contrato import acrescimos, quebras

REF = "#/components/schemas/"
ANTES = {
    "paths": {"/api/alertas": {"post": {"requestBody": {"content": {"application/json": {
        "schema": {"$ref": REF + "Alerta"}}}}}}},
    "components": {"schemas": {
        "Alerta": {"properties": {"valor": {}, "limite": {}}, "required": ["valor", "limite"]},
        "AlertaResposta": {"properties": {"chamado": {}, "novo": {}}}}},
}


@pytest.fixture
def agora():
    return copy.deepcopy(ANTES)


def test_igual_nao_quebra(agora):
    assert quebras(ANTES, agora) == []


def test_operacao_que_sumiu(agora):
    agora["paths"] = {"/api/avisos": agora["paths"]["/api/alertas"]}
    assert quebras(ANTES, agora) == ["sumiu: POST /api/alertas"]
    assert acrescimos(ANTES, agora) == ["novo: POST /api/avisos"]


def test_campo_que_o_cliente_lia(agora):
    del agora["components"]["schemas"]["AlertaResposta"]["properties"]["novo"]
    assert quebras(ANTES, agora) == ["sumiu da resposta: AlertaResposta.novo"]


def test_campo_novo_obrigatorio_no_pedido(agora):
    alerta = agora["components"]["schemas"]["Alerta"]
    alerta["properties"]["unidade"] = {}
    alerta["required"].append("unidade")
    assert quebras(ANTES, agora) == ["agora exige: Alerta.unidade"]


def test_campo_novo_opcional_nao_quebra(agora):
    esquemas = agora["components"]["schemas"]
    esquemas["Alerta"]["properties"]["bateria"] = {}
    esquemas["AlertaResposta"]["properties"]["situacao"] = {}
    assert quebras(ANTES, agora) == []


def test_o_pedido_que_pede_menos_nao_quebra(agora):
    alerta = agora["components"]["schemas"]["Alerta"]
    del alerta["properties"]["limite"]
    alerta["required"].remove("limite")
    assert quebras(ANTES, agora) == []
