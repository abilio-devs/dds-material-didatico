"""Testes da Tarefa 2 do Para casa do BD12. Rode: pytest casa"""
import pytest

from busca_casa import mais_parecido, vetor_do_texto


def test_vetor_soma_palavras_conhecidas():
    assert vetor_do_texto("Projetor desligando") == pytest.approx([1.0, 0.0, 1.0])


def test_vetor_minusculas_e_pontuacao():
    assert vetor_do_texto("PROJETOR, sem IMAGEM!") == pytest.approx([1.8, 0.0, 0.0])


def test_vetor_sem_palavra_conhecida():
    assert vetor_do_texto("teclado quebrado") == [0.0, 0.0, 0.0]


def test_mais_parecido():
    assert mais_parecido("O datashow não liga") == 104
    assert mais_parecido("wi-fi caiu de novo") == 102
    assert mais_parecido("tela do projetor escura") == 101


def test_mais_parecido_sem_palavra_conhecida():
    assert mais_parecido("teclado quebrado") is None
