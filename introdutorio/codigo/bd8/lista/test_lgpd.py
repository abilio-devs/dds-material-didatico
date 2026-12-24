"""Testes do exercício 14 da Lista do BD8. Rode: pytest lista"""
import copy

import pytest

from lgpd import mascarar_email, mascarar_telefone, pseudonimizar

CHAMADOS = [
    {"numero": 52, "descricao": "Webcam da coordenação sem imagem", "sala": "Coordenação",
     "id_usuario": 15, "nome": "Carolina Duarte", "email": "carolina.duarte@example.com"},
    {"numero": 68, "descricao": "Teclado com teclas presas", "sala": "204",
     "id_usuario": 1, "nome": "Caio Nunes", "email": "caio.nunes@example.com"},
    {"numero": 74, "descricao": "Computador 7 com tela preta", "sala": "Lab 3",
     "id_usuario": 1, "nome": "Caio Nunes", "email": "caio.nunes@example.com"},
]


def test_mascarar_email():
    assert mascarar_email("caio.nunes@example.com") == "c***@example.com"


def test_mascarar_email_curto():
    assert mascarar_email("a@x.com") == "a***@x.com"


def test_mascarar_email_sem_arroba():
    with pytest.raises(ValueError):
        mascarar_email("caio.nunes")


def test_mascarar_telefone_celular():
    assert mascarar_telefone("(11) 98765-0002") == "(**) *****-0002"


def test_mascarar_telefone_fixo():
    assert mascarar_telefone("(11) 3456-0103") == "(**) ****-0103"


def test_pseudonimizar_tira_nome_e_email():
    lista_nova, _ = pseudonimizar(CHAMADOS)
    for chamado in lista_nova:
        assert set(chamado) == {"numero", "descricao", "sala", "usuario"}


def test_pseudonimizar_mesmo_usuario_mesmo_pseudonimo():
    lista_nova, tabela = pseudonimizar(CHAMADOS)
    assert [c["usuario"] for c in lista_nova] == ["U01", "U02", "U02"]
    assert tabela == {"U01": 15, "U02": 1}


def test_pseudonimizar_nao_muda_a_lista_recebida():
    original = copy.deepcopy(CHAMADOS)
    pseudonimizar(CHAMADOS)
    assert original == CHAMADOS
