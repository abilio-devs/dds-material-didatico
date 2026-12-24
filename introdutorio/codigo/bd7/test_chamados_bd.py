"""Testes do programa de chamados 2.0 (chamados_bd.py). Rode: pytest test_chamados_bd.py

Cada teste recebe a `conexao` do conftest.py: um rascunho com o banco do livro,
desfeito no fim. Por isso dá para abrir chamado à vontade.
"""
from chamados_bd import (
    abrir_chamado,
    buscar_usuario,
    listar_abertos,
    relatorio_por_tecnico,
)


def test_buscar_usuario_pelo_email(conexao):
    assert buscar_usuario(conexao, "caio.nunes@example.com") == 1
    assert buscar_usuario(conexao, "ninguem@example.com") is None


def test_buscar_usuario_nao_cai_na_injecao(conexao):
    assert buscar_usuario(conexao, "x' OR '1'='1") is None


def test_abrir_chamado_devolve_o_numero_novo(conexao):
    numero = abrir_chamado(conexao, "Tomada da bancada 2 sem energia", "Lab 3", "alta", 7)
    assert numero == 81
    status, usuario = conexao.execute(
        "SELECT status, id_usuario FROM chamado WHERE numero = %s", (numero,)).fetchone()
    assert (status, usuario) == ("aberto", 7)


def test_abrir_chamado_com_aspa_na_descricao(conexao):
    numero = abrir_chamado(conexao, "Projetor da sala do prof. D'Ávila", "105", "média", 2)
    descricao = conexao.execute(
        "SELECT descricao FROM chamado WHERE numero = %s", (numero,)).fetchone()[0]
    assert descricao == "Projetor da sala do prof. D'Ávila"


def test_listar_abertos_pela_urgencia(conexao):
    abertos = listar_abertos(conexao)
    assert [linha[0] for linha in abertos] == [74, 80, 68, 77, 79, 52, 70, 75]
    assert abertos[0][4:] == (2, "Caio Nunes")


def test_chamado_novo_entra_na_fila_certa(conexao):
    numero = abrir_chamado(conexao, "Sem internet no 105", "105", "alta", 3)
    assert [linha[0] for linha in listar_abertos(conexao)][:3] == [74, 80, numero]


def test_relatorio_por_tecnico(conexao):
    relatorio = relatorio_por_tecnico(conexao)
    assert relatorio[0] == ("Elaine Freitas", 16)
    assert relatorio[-1] == ("Gisele Matos", 0)
    assert sum(total for _, total in relatorio) == 82
