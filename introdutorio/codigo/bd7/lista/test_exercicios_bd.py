"""Testes dos exercícios 15 e 16 da Lista do BD7. Rode: pytest lista

Falham até você completar o exercicios_bd.py. A fixture `conexao` vem do conftest.py da
pasta do projeto: um rascunho com o banco do livro, desfeito no fim de cada teste.
"""
from datetime import datetime

from exercicios_bd import buscar_por_sala, fechar_chamado, resumo_por_status


def test_15a_chamados_da_biblioteca(conexao):
    chamados = buscar_por_sala(conexao, "Biblioteca")
    assert len(chamados) == 15
    assert chamados[0] == (7, "Senha do aluno expirou", "fechado")
    assert [numero for numero, _, _ in chamados] == sorted(numero for numero, _, _ in chamados)


def test_15a_sala_sem_chamado_e_injecao(conexao):
    assert buscar_por_sala(conexao, "Sala 999") == []
    assert buscar_por_sala(conexao, "x' OR '1'='1") == []


def test_15b_resumo_por_status(conexao):
    assert resumo_por_status(conexao) == {"aberto": 8, "em atendimento": 9, "fechado": 63}


def test_15b_status_sem_chamado_aparece_com_zero(conexao):
    conexao.execute("UPDATE chamado SET status = 'em atendimento' WHERE status = 'aberto'")
    assert resumo_por_status(conexao) == {"aberto": 0, "em atendimento": 17, "fechado": 63}


def test_16_fecha_o_chamado(conexao):
    quando = datetime(2026, 12, 21, 16, 0)
    assert fechar_chamado(conexao, 74, quando) is True
    linha = conexao.execute(
        "SELECT status, data_fechamento FROM chamado WHERE numero = 74").fetchone()
    assert linha == ("fechado", quando)


def test_16_nao_fecha_duas_vezes_nem_numero_que_nao_existe(conexao):
    quando = datetime(2026, 12, 21, 16, 0)
    assert fechar_chamado(conexao, 1, quando) is False       # o 1 já está fechado
    assert fechar_chamado(conexao, 999, quando) is False     # não existe
    data = conexao.execute("SELECT data_fechamento FROM chamado WHERE numero = 1").fetchone()[0]
    assert data == datetime(2026, 9, 1, 11, 40)              # a data antiga não mudou


def test_16_so_um_chamado_muda(conexao):
    fechar_chamado(conexao, 74, datetime(2026, 12, 21, 16, 0))
    fechados = conexao.execute("SELECT count(*) FROM chamado WHERE status = 'fechado'").fetchone()[0]
    assert fechados == 64
