"""Confere os exercícios 16 e 17 da Lista. Crie as classes em classes_treino.py."""
import pytest

treino = pytest.importorskip("classes_treino", reason="crie o arquivo classes_treino.py")


def test_ex16_passar():
    cartao = treino.Cartao(12)
    cartao.passar()
    assert (cartao.saldo, cartao.viagens()) == (7, 1)


def test_ex16_sem_saldo():
    cartao = treino.Cartao(4)
    with pytest.raises(ValueError):
        cartao.passar()
    assert (cartao.saldo, cartao.viagens()) == (4, 0)


def test_ex16_recarregar():
    cartao = treino.Cartao(0)
    cartao.recarregar(20)
    assert cartao.viagens() == 4
    for valor in (0, -10):
        with pytest.raises(ValueError):
            cartao.recarregar(valor)


def test_ex16_saldo_so_para_leitura():
    with pytest.raises(AttributeError):
        treino.Cartao(5).saldo = 1000


def test_ex17_ordem_de_chegada():
    fila = treino.Fila()
    fila.chegar("Ana")
    fila.chegar("Beto")
    assert [fila.chamar().nome, fila.chamar().nome] == ["Ana", "Beto"]


def test_ex17_preferencial_primeiro():
    fila = treino.Fila()
    fila.chegar("Ana")
    fila.chegar("Dona Lia", preferencial=True)
    fila.chegar("Seu Rui", preferencial=True)
    assert [fila.chamar().nome for _ in range(3)] == ["Dona Lia", "Seu Rui", "Ana"]


def test_ex17_numero_nao_se_repete():
    fila = treino.Fila()
    fila.chegar("Ana")
    fila.chamar()
    senha = fila.chegar("Beto")
    assert (senha.numero, fila.esperando()) == (2, 1)


def test_ex17_fila_vazia():
    with pytest.raises(ValueError):
        treino.Fila().chamar()
