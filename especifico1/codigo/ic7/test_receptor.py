import json

import pytest

from receptor import abrir_banco, faltaram, tratar


@pytest.fixture
def banco():
    b = abrir_banco(":memory:")
    yield b
    b.close()


def leitura(seq, partida=7, **mais):
    return json.dumps({"id": "estacao-lab2", "partida": partida, "seq": seq, "temp_c": 29.2} | mais)


def quantas(banco):
    return banco.execute("SELECT count(*) FROM leituras").fetchone()[0]


def test_guarda(banco):
    assert tratar(banco, leitura(1), "08:00") == "guardada"
    assert quantas(banco) == 1


def test_repetida_nao_entra_duas_vezes(banco):
    tratar(banco, leitura(1), "08:00")
    assert tratar(banco, leitura(1), "08:01") == "repetida"
    assert quantas(banco) == 1


def test_reiniciou_nao_e_repetida(banco):
    tratar(banco, leitura(1), "08:00")
    assert tratar(banco, leitura(1, partida=8), "08:01") == "guardada"


def test_estragada_nao_derruba(banco):
    for texto in ("", "{\"id\":", "[1, 2]", "29.2", '{"id": "estacao-lab2"}', leitura(3, temp_c="quente"), leitura(3, temp_c=None)):
        assert tratar(banco, texto, "08:00") == "estragada", texto
    assert quantas(banco) == 0


def test_faltaram(banco):
    for seq in (3, 4, 7, 8, 10):
        tratar(banco, leitura(seq), "08:00")
    tratar(banco, leitura(90, partida=8), "08:00")
    assert faltaram(banco, "estacao-lab2", 7) == 3


def test_faltaram_sem_nada(banco):
    assert faltaram(banco, "estacao-lab9", 7) == 0
