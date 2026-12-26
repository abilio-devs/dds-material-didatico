"""Testes sem máquina ligada: nós de mentira respondem no lugar dela."""
import json
from datetime import UTC, datetime

import pytest

import explorar
from comandar import mudar_meta
from ponte import mensagem


class NoFalso:
    def __init__(self, nome, filhos=(), limite=10**9):
        self.nome, self.filhos, self.limite, self.valor = nome, filhos, limite, 100

    def get_children(self):
        return self.filhos

    def write_value(self, valor, tipo=None):
        self.valor = min(valor, self.limite)

    def read_value(self):
        return self.valor


def test_percorrer(monkeypatch):
    monkeypatch.setattr(explorar, "descrever", lambda no: no.nome)
    arvore = NoFalso("Injetora3", [NoFalso("Temperatura", [NoFalso("EURange")]), NoFalso("Pressao")])
    assert explorar.percorrer(arvore) == ["Injetora3", "  Temperatura", "    EURange", "  Pressao"]


def test_meta_le_de_volta():
    assert mudar_meta(NoFalso("MetaPecas"), 120, (0, 500)) == 120
    assert mudar_meta(NoFalso("MetaPecas", limite=80), 120, (0, 500)) == 80      # a máquina cortou


def test_meta_recusada_nao_chega_na_maquina():
    no = NoFalso("MetaPecas")
    for ruim in (-1, 501, 12.5, "120", True):
        with pytest.raises(ValueError):
            mudar_meta(no, ruim, (0, 500))
    assert no.valor == 100


def test_mensagem():
    quando = datetime(2027, 6, 7, 11, 0, tzinfo=UTC)
    topico, texto = mensagem("eq1", "Injetora3", "Pressão", "bar", 88.5, True, quando)
    assert topico == "fabrica/eq1/injetora3/pressao"
    assert json.loads(texto) == {"valor": 88.5, "unidade": "bar", "boa": True, "medido_em": "2027-06-07T11:00:00+00:00"}


def test_mensagem_sem_medida():
    texto = mensagem("eq1", "Injetora3", "Temperatura", "°C", 0.0, False, datetime(2027, 6, 7, tzinfo=UTC))[1]
    assert json.loads(texto)["valor"] is None and json.loads(texto)["boa"] is False
