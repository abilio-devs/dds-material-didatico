"""Testes da mensagem. Rode com: python -m pytest test_sensor.py"""
import json

from sensor import montar_leitura
from servidor import responder


def test_campos():
    assert montar_leitura("Lab 2", 25.0) == {"sala": "Lab 2", "temperatura": 25.0, "alerta": False}


def test_acima_do_limite_e_alerta():
    assert montar_leitura("Lab 2", 30.5)["alerta"] is True


def test_exatamente_no_limite_ainda_nao():
    assert montar_leitura("Lab 2", 30)["alerta"] is False


def test_o_servidor_aceita():
    codigo, _ = responder("POST", "/leituras", json.dumps(montar_leitura("Lab 2", 31.5)))
    assert codigo == 201


def test_o_servidor_recusa_temperatura_em_texto():
    codigo, resposta = responder("POST", "/leituras", '{"sala": "Lab 2", "temperatura": "quente", "alerta": true}')
    assert codigo == 400
    assert "número" in resposta["erro"]
