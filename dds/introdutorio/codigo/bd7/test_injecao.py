"""Testes do injecao.py: o jeito errado cai no ataque, o certo não."""
import psycopg
import pytest

from injecao import buscar_certo, buscar_errado


def test_os_dois_jeitos_acham_a_biblioteca(conexao):
    assert len(buscar_errado(conexao, "Biblioteca")) == len(buscar_certo(conexao, "Biblioteca")) == 15


def test_or_1_igual_1_traz_tudo_no_jeito_errado(conexao):
    assert len(buscar_errado(conexao, "x' OR '1'='1")) == 80
    assert buscar_certo(conexao, "x' OR '1'='1") == []


def test_delete_escondido_so_roda_no_jeito_errado(conexao):
    ataque = "x'; DELETE FROM andamento; --"
    assert buscar_certo(conexao, ataque) == []
    assert conexao.execute("SELECT count(*) FROM andamento").fetchone()[0] == 28
    buscar_errado(conexao, ataque)
    assert conexao.execute("SELECT count(*) FROM andamento").fetchone()[0] == 0


def test_sala_com_aspa_quebra_o_jeito_errado(conexao):
    assert buscar_certo(conexao, "Sala do D'Ávila") == []
    with pytest.raises(psycopg.errors.SyntaxError), conexao.transaction():
        buscar_errado(conexao, "Sala do D'Ávila")
