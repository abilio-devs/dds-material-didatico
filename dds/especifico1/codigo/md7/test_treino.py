"""Confere os exercícios 16 e 17 da Lista. Crie as funções em portas_treino.py."""
import pytest

treino = pytest.importorskip("portas_treino", reason="crie o arquivo portas_treino.py")


@pytest.mark.parametrize("tentativas, maximo, esperado", [
    (4, 60, [1, 2, 4, 8]),
    (8, 60, [1, 2, 4, 8, 16, 32, 60, 60]),
    (1, 60, [1]),
    (0, 60, []),
])
def test_ex16_esperas(tentativas, maximo, esperado):
    assert treino.esperas(tentativas, maximo) == esperado


@pytest.mark.parametrize("texto, esperado", [
    ("chave=abc123", "chave=***"),
    ("sala=105 chave=abc123 valor=31", "sala=105 chave=*** valor=31"),
    ("sala=105 valor=31", "sala=105 valor=31"),
    ("senha=gato chave=x1", "senha=*** chave=***"),
])
def test_ex17_esconder(texto, esperado):
    assert treino.esconder(texto) == esperado
