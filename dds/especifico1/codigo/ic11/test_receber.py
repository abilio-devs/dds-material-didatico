import json

from banco import abrir_banco
from receber import receber

CERTA = {"id": "estacao-lab2", "partida": 7, "seq": 1, "sala": "Lab 2", "temp_c": 25.4, "qualidade": "boa",
         "medido_em": 1801000000, "nao_enviadas": 0}


def mandar(banco, **mudancas):
    return receber(banco, json.dumps(CERTA | mudancas), 1801000009)


def test_nova_fica_no_banco_com_as_duas_horas():
    banco = abrir_banco(":memory:")
    resultado, leitura = mandar(banco)
    assert resultado == "nova" and leitura["sala"] == "Lab 2"
    assert banco.execute("SELECT medido_em, chegou_em FROM leituras").fetchall() == [(1801000000, 1801000009)]


def test_repetida():
    banco = abrir_banco(":memory:")
    assert [mandar(banco)[0], mandar(banco)[0], mandar(banco, partida=8)[0]] == ["nova", "repetida", "nova"]


def test_estragada_nao_para():
    banco = abrir_banco(":memory:")
    for texto in ("", "oi", "[1, 2]", "3", '{"id": "x"}', json.dumps(CERTA | {"temp_c": "quente"}), json.dumps(CERTA | {"temp_c": None})):
        assert receber(banco, texto, 1) == ("estragada", None), texto
    assert banco.execute("SELECT count(*) FROM leituras").fetchone() == (0,)


def test_sem_hora_serve():
    assert mandar(abrir_banco(":memory:"), medido_em=None)[0] == "nova"
