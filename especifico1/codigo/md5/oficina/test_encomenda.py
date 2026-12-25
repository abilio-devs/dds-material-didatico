"""Confere a Oficina da portaria: o vida.json e o encomenda.py desta pasta."""
import json
from datetime import datetime, timedelta
from pathlib import Path

import pytest

portaria = pytest.importorskip("encomenda", reason="crie o arquivo encomenda.py")

VIDA = json.loads(Path(__file__).with_name("vida.json").read_text(encoding="utf-8"))
DESENHO = {(t["de"], t["evento"]): t["para"] for t in VIDA["transicoes"]}
CHEGOU = datetime(2027, 4, 5, 10, 0)
EVENTOS = {
    "retirar": lambda e: e.retirar("302"),
    "guardar": lambda e: e.guardar(CHEGOU + timedelta(days=5)),
    "recusar": lambda e: e.recusar(),
    "devolver": lambda e: e.devolver(CHEGOU + timedelta(days=30)),
}
CAMINHO = {
    "na portaria": [],
    "no depósito": ["guardar"],
    "recusada": ["recusar"],
    "retirada": ["retirar"],
    "devolvida": ["recusar", "devolver"],
}


def encomenda_em(estado):
    """Leva uma encomenda nova até o estado pedido."""
    encomenda = portaria.Encomenda("302", CHEGOU)
    for evento in CAMINHO[estado]:
        EVENTOS[evento](encomenda)
    return encomenda


@pytest.mark.parametrize("evento", EVENTOS)
@pytest.mark.parametrize("estado", CAMINHO)
def test_desenho_e_codigo(estado, evento):
    encomenda = encomenda_em(estado)
    esperado = DESENHO.get((estado, evento))
    if esperado:
        EVENTOS[evento](encomenda)
    else:
        with pytest.raises(ValueError):
            EVENTOS[evento](encomenda)
    assert encomenda.situacao == (esperado or estado)


def test_limite_outra_unidade_nao_retira():
    encomenda = encomenda_em("na portaria")
    with pytest.raises(ValueError):
        encomenda.retirar("303")
    assert encomenda.situacao == "na portaria"


def test_limite_com_4_dias_nao_vai_para_o_deposito():
    encomenda = encomenda_em("na portaria")
    with pytest.raises(ValueError):
        encomenda.guardar(CHEGOU + timedelta(days=4))


def test_limite_com_29_dias_nao_devolve():
    encomenda = encomenda_em("no depósito")
    with pytest.raises(ValueError):
        encomenda.devolver(CHEGOU + timedelta(days=29))
    assert encomenda.situacao == "no depósito"
