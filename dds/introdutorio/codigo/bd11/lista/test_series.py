"""Testes do exercício 14 da Lista do BD11. Rode: pytest lista"""
import csv
from pathlib import Path

import pytest

from series import lacunas, media_movel, tempo_ligado

DADOS = Path(__file__).resolve().parent.parent / "dados" / "leituras.csv"


def ler(sessao):
    with open(DADOS, encoding="utf-8", newline="") as arquivo:
        return [{"t_s": int(x["t_s"]), "ventilador": x["ventilador"] == "1",
                 "temp_c": float(x["temp_c"])}
                for x in csv.DictReader(arquivo) if x["sessao"] == sessao]


def leituras(tempos, ligado=None):
    ligado = ligado or [0] * len(tempos)
    return [{"t_s": t, "ventilador": bool(v)} for t, v in zip(tempos, ligado)]


def test_lacunas_exemplo():
    assert lacunas(leituras([0, 5, 15, 20, 35])) == [(5, 15), (20, 35)]


def test_lacunas_sem_buraco_e_fora_de_ordem():
    assert lacunas(leituras([10, 0, 5])) == []


def test_lacunas_na_sessao_do_livro():
    buracos = lacunas(ler("2026-12-08-lab2"))
    assert len(buracos) == 6  # o DHT22 falhou 6 vezes nessa hora
    assert buracos[0] == (65, 75)


def test_tempo_ligado_exemplo():
    assert tempo_ligado(leituras([0, 5, 10, 15, 20], [0, 1, 1, 0, 1])) == [(5, 10), (20, 20)]


def test_tempo_ligado_nunca_ligou():
    assert tempo_ligado(leituras([0, 5, 10])) == []


def test_tempo_ligado_fora_de_ordem():
    assert tempo_ligado(leituras([10, 0, 5], [1, 0, 1])) == [(5, 10)]


def test_tempo_ligado_na_sessao_do_livro():
    trechos = tempo_ligado(ler("2026-12-08-lab2"))
    assert len(trechos) == 4  # a histerese do EL10: liga em 28 °C, desliga em 26 °C
    assert trechos[0] == (145, 700)
    assert trechos[-1] == (3345, 3595)  # acabou com o ventilador ligado


def test_media_movel_exemplo():
    assert media_movel([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]


def test_media_movel_de_um_minuto():
    temperaturas = [x["temp_c"] for x in ler("2026-12-08-lab2")][:24]
    medias = media_movel(temperaturas, 12)
    assert len(medias) == 13
    assert medias[0] == 27.09


@pytest.mark.parametrize("janela", [0, 5])
def test_media_movel_janela_errada(janela):
    with pytest.raises(ValueError):
        media_movel([1, 2, 3, 4], janela)
