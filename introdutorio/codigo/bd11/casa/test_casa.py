"""Testes da Tarefa 2 do Para casa do BD11. Rode: pytest casa (ou este arquivo no Pydroid 3)."""
from pathlib import Path

from casa_estacao import ler, resumo_por_minuto

ARQUIVO = Path(__file__).parent / "monitor_casa.txt"


def test_so_leituras():
    leituras = ler(ARQUIVO)
    assert len(leituras) == 35  # 37 linhas: a "pronta" e o erro do DHT22 ficam de fora


def test_data_hora():
    leituras = ler(ARQUIVO)
    assert leituras[0]["data_hora"] == "2026-12-20 08:00:00"
    assert leituras[1]["data_hora"] == "2026-12-20 08:00:05"
    assert leituras[-1]["data_hora"] == "2026-12-20 08:02:55"


def test_outro_inicio():
    from datetime import datetime
    leituras = ler(ARQUIVO, datetime(2026, 12, 20, 13, 59, 30))
    assert leituras[6]["data_hora"] == "2026-12-20 14:00:00"


def test_resumo():
    resumo = resumo_por_minuto(ler(ARQUIVO))
    assert list(resumo) == ["08:00", "08:01", "08:02"]
    assert resumo["08:00"] == {"n": 12, "media": 27.9, "alertas": 7}
    assert resumo["08:01"]["n"] == 11  # o minuto da lacuna


def test_resumo_vazio():
    assert resumo_por_minuto([]) == {}
