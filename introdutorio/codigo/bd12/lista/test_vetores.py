"""Testes da Lista do BD12 (exercícios 2 e 12). Rode: pytest lista"""
import math
from pathlib import Path

import pytest

from vetores import distancia_cosseno, distancia_euclidiana, ler_vetores, mais_parecidos

CSV = Path(__file__).resolve().parent.parent / "dados" / "vetores_chamados.csv"


def test_euclidiana():
    assert distancia_euclidiana([0, 0], [3, 4]) == 5
    assert distancia_euclidiana([1, 1, 1], [1, 1, 1]) == 0


def test_euclidiana_tamanhos_diferentes():
    with pytest.raises(ValueError):
        distancia_euclidiana([1, 2], [1, 2, 3])


def test_cosseno_mesma_direcao_e_perpendicular():
    assert math.isclose(distancia_cosseno([1, 1], [2, 2]), 0, abs_tol=1e-9)   # só o tamanho muda
    assert math.isclose(distancia_cosseno([1, 0], [0, 1]), 1)                 # 90 graus
    assert math.isclose(distancia_cosseno([1, 0], [-1, 0]), 2)                # opostos


def test_cosseno_do_passo_1():
    assert round(distancia_cosseno([1.0, 1.0, 0.0], [1.0, 0.0, 0.0]), 3) == 0.293


def test_cosseno_vetor_zero_e_tamanhos():
    with pytest.raises(ValueError):
        distancia_cosseno([0, 0], [1, 2])
    with pytest.raises(ValueError):
        distancia_cosseno([1, 2], [1, 2, 3])


def test_ler_vetores():
    vetores = ler_vetores(CSV)
    assert len(vetores) == 80
    assert all(len(v) == 32 for v in vetores.values())
    assert isinstance(next(iter(vetores)), int)
    assert vetores[1][0] == 0.2643


def test_mais_parecidos_pequeno():
    vetores = {1: [1, 0], 2: [0, 1], 3: [1, 1], 4: [2, 0.1]}
    resposta = mais_parecidos([1, 0], vetores, k=2)
    assert [n for n, _ in resposta] == [1, 4]
    assert resposta[0][1] == pytest.approx(0, abs=1e-9)


def test_mais_parecidos_ignora_o_proprio():
    vetores = {1: [1, 0], 2: [0, 1], 3: [1, 1]}
    assert [n for n, _ in mais_parecidos([1, 0], vetores, k=5, ignorar=1)] == [3, 2]


def test_mais_parecidos_empate_pelo_numero():
    vetores = {9: [0, 1], 2: [0, 3], 5: [1, 0]}
    assert [n for n, _ in mais_parecidos([0, 1], vetores, k=2)] == [2, 9]


def test_mais_parecidos_igual_ao_pgvector():
    vetores = ler_vetores(CSV)
    resposta = mais_parecidos(vetores[44], vetores, k=5, ignorar=44)
    assert [n for n, _ in resposta] == [69, 55, 17, 62, 2]            # o mesmo da consulta 4.2
    assert round(resposta[0][1], 3) == 0.106
