"""Testes do exercício 15 da Lista do BD11. Rode: pytest lista

O teste guarda só uma "impressão digital" (hash) de cada resposta aceita: dá para saber se
bateu, mas não dá para ler a resposta. Alguns casos aceitam dois tipos (está no Guia).
"""
import hashlib

import pytest

from qual_banco import CASOS

TIPOS = {"relacional", "documento", "chave-valor", "grafo", "colunar", "series temporais"}
ACEITAS = {1: ["804911877a"], 2: ["fb58dbe7d0", "93d41169a3"], 3: ["014f33a6b8"],
           4: ["eb98640cbc"], 5: ["1e128cb707", "d54610aed7"], 6: ["46d30feb98"],
           7: ["08e96c0e11"], 8: ["e89e77cc4e"], 9: ["c2e9bb33b6", "74fef7e967"],
           10: ["1376a1ea54"], 11: ["5db66591b7"], 12: ["3dd1d617a9"]}


def digital(caso, tipo):
    return hashlib.sha256(f"{caso}:{tipo}".encode()).hexdigest()[:10]


@pytest.mark.parametrize("caso", sorted(ACEITAS))
def test_caso(caso):
    resposta = CASOS[caso]
    assert resposta is not None, "falta responder"
    assert resposta in TIPOS, f"{resposta!r} não é um dos tipos: {sorted(TIPOS)}"
    assert digital(caso, resposta) in ACEITAS[caso], "não é o tipo que melhor resolve: releia o caso"
