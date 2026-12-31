"""Rode com: python -m pytest. O conferir_feira.py é você quem cria, com problemas(texto)."""
import json
from pathlib import Path

from conferir_feira import problemas

CERTO = (Path(__file__).parent / "agenda/feira.json").read_text(encoding="utf-8")


def mudar(**novo):
    return json.dumps(json.loads(CERTO) | novo)


def test_o_arquivo_de_hoje_esta_certo():
    assert problemas(CERTO) == []


def test_a_virgula_da_teresa():
    linha_quebrada = CERTO.replace('"2027-11-13", ', '"2027-11-13" ')
    [frase] = problemas(linha_quebrada)
    assert "linha 2" in frase


def test_data_que_nao_existe():
    [frase] = problemas(mudar(datas=["2027-11-31"]))
    assert "2027-11-31" in frase


def test_a_mesma_pessoa_em_duas_barracas():
    repetida = [{"numero": 1, "o_que": "Cestos", "de_quem": "Dirceu"}, {"numero": 2, "o_que": "Mel", "de_quem": "Dirceu"}]
    [frase] = problemas(mudar(barracas=repetida))
    assert "Dirceu" in frase
