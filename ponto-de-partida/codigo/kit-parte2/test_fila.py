"""Testes da fila. Rode com: python -m pytest test_fila.py"""
from fila import CHAMADOS, contar_por_sala, mais_antigo, merece_visita


def test_conta_por_sala():
    assert contar_por_sala(CHAMADOS) == {"Lab 2": 2, "204": 1, "Biblioteca": 1}


def test_exatamente_24_horas_ainda_nao_merece_visita():
    assert merece_visita({"horas": 24, "fechado": False}) is False


def test_mais_antigo_ignora_os_fechados():
    assert mais_antigo(CHAMADOS)["problema"] == "Computador 5 trava"


def test_mais_antigo_nao_depende_da_ordem():
    assert mais_antigo(CHAMADOS[::-1])["problema"] == "Computador 5 trava"


def test_todos_fechados_devolve_none():
    fechados = [{"sala": "204", "problema": "Mouse falhando", "horas": 3, "fechado": True}]
    assert mais_antigo(fechados) is None
