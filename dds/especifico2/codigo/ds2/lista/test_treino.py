"""Confere o exercício 17 da Lista. Crie a função em suporte.py."""
from datetime import date

import pytest

suporte = pytest.importorskip("suporte", reason="crie o arquivo suporte.py")

HOJE = date(2027, 8, 16)


@pytest.mark.parametrize("fim, esperado", [
    (date(2027, 8, 15), "sem suporte"),
    (date(2027, 8, 16), "troque já"),        # o último dia ainda tem suporte
    (date(2027, 12, 31), "troque já"),       # faltam 137 dias
    (date(2028, 2, 12), "troque já"),        # 180 dias em ponto
    (date(2028, 2, 13), "planeje"),          # 181
    (date(2028, 8, 15), "planeje"),          # 365 dias em ponto
    (date(2028, 8, 16), "tranquilo"),
    (None, "pesquise"),                      # ninguém anotou a data
])
def test_situacao(fim, esperado):
    assert suporte.situacao(fim, HOJE) == esperado
