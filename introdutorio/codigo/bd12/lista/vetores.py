"""Lista de prática do BD12, exercícios 2 e 12: vetores em Python puro (sem bibliotecas).

Complete as funções no lugar do `raise NotImplementedError` e rode: pytest lista
Use o distancia.py do Passo 1 como modelo (produto escalar, norma, cosseno).
"""
import csv  # noqa: F401  (para o ler_vetores)
import math  # noqa: F401  (para a raiz quadrada)


def distancia_euclidiana(a, b):
    """A distância "de régua" entre as pontas das setas (o <-> do pgvector).
    Tamanhos diferentes: ValueError."""
    raise NotImplementedError


def distancia_cosseno(a, b):
    """1 - cosseno (o <=> do pgvector). Tamanhos diferentes ou vetor só de zeros: ValueError."""
    raise NotImplementedError


def ler_vetores(caminho):
    """{numero_chamado: [32 floats]} do vetores_chamados.csv (número como int)."""
    raise NotImplementedError


def mais_parecidos(alvo, vetores, k=5, ignorar=None):
    """Os k mais perto do vetor alvo: [(numero, distancia), ...], da menor distância para a
    maior; no empate, pelo número. O número `ignorar` (o próprio chamado) fica de fora."""
    raise NotImplementedError
