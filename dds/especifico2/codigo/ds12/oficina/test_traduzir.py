"""Rode com: python -m pytest. O traduzir.py é você quem cria, com da_serra(texto, cadastro) e do_vale(texto)."""
import json
from pathlib import Path

import pytest

from traduzir import da_serra, do_vale

AQUI = Path(__file__).parent
CADASTRO = json.loads((AQUI / "cadastro.json").read_text(encoding="utf-8"))
SERRA = (AQUI / "mensagens/serra.json").read_text(encoding="utf-8")
VALE = (AQUI / "mensagens/vale.xml").read_text(encoding="utf-8")


def test_a_serra_vira_o_nosso_formato():
    assert da_serra(SERRA, CADASTRO) == {"estufa": "1", "temp_c": 35.5, "medido_em": "2027-10-18T14:10:00-03:00"}


def test_o_vale_vira_o_nosso_formato():
    assert do_vale(VALE) == {"estufa": "3", "temp_c": 35.1, "medido_em": "2027-10-18T14:12:00-03:00"}


def test_sensor_sem_cadastro_nao_vira_estufa_nenhuma():
    with pytest.raises(ValueError):
        da_serra(SERRA.replace("SR-07", "SR-99"), CADASTRO)


def test_se_o_vale_mudar_a_unidade_a_gente_percebe():
    with pytest.raises(ValueError):
        do_vale(VALE.replace('unidade="C"', 'unidade="F"'))
