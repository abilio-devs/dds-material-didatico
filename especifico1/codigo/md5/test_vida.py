"""Compara o desenho (vida.json) com o código (helpdesk.py), combinação por combinação."""
import json
from datetime import datetime, timedelta
from pathlib import Path

import pytest

import helpdesk as hd

VIDA = json.loads(Path(__file__).with_name("vida.json").read_text(encoding="utf-8"))
OITO = datetime(2027, 4, 5, 8, 0)
CARLA = hd.Tecnico("T03", "Carla")

# Como o teste provoca cada evento, sempre com as condições cumpridas.
EVENTOS = {
    "assumir": lambda c: c.assumir(CARLA),
    "resolver": lambda c: c.resolver(CARLA, OITO),
    "confirmar": lambda c: c.confirmar(OITO),
    "recusar": lambda c: c.recusar("Continua sem som"),
    "fechar_sem_resposta": lambda c: c.fechar_sem_resposta(OITO + timedelta(hours=72)),
    "reabrir": lambda c: c.reabrir("Parou de novo", OITO + timedelta(hours=1)),
}
CAMINHO = {
    "aberto": [],
    "em atendimento": ["assumir"],
    "resolvido": ["assumir", "resolver"],
    "fechado": ["assumir", "resolver", "confirmar"],
}
DESENHO = {(t["de"], t["evento"]): t["para"] for t in VIDA["transicoes"]}
TODOS = list(dict.fromkeys([*EVENTOS, *(t["evento"] for t in VIDA["transicoes"])]))


def chamado_em(estado):
    """Leva um chamado novo até o estado pedido, pelos métodos."""
    chamado = hd.Chamado(1, hd.Solicitante("Denise", "Professores"), "105", "média", OITO)
    for evento in CAMINHO[estado]:
        EVENTOS[evento](chamado)
    return chamado


@pytest.mark.parametrize("evento", TODOS)
@pytest.mark.parametrize("estado", CAMINHO)
def test_desenho_e_codigo(estado, evento):
    chamado = chamado_em(estado)
    esperado = DESENHO.get((estado, evento), estado)   # sem seta, fica onde está
    if not hasattr(chamado, evento):
        assert esperado == estado, f"o desenho tem '{evento}', e a classe não tem o método"
        return
    assert evento in EVENTOS, f"ensine o teste a chamar '{evento}', na lista EVENTOS"
    try:
        EVENTOS[evento](chamado)
    except ValueError:
        pass                                           # recusou com uma mensagem
    assert chamado.situacao == esperado


def recusado():
    """Um chamado que o técnico resolveu e a solicitante recusou."""
    chamado = chamado_em("resolvido")
    chamado.recusar("Continua sem som")
    return chamado


def test_volta_para_o_mesmo_tecnico():
    assert recusado().tecnico is CARLA


def test_volta_com_o_motivo_guardado():
    ultimo = recusado().comentarios[-1]
    assert (ultimo.autor, ultimo.texto) == ("Denise", "Continua sem som")


def test_volta_e_a_espera_recomeca():
    chamado = recusado()
    chamado.resolver(CARLA, OITO + timedelta(hours=30))
    assert chamado.fechar_sem_resposta(OITO + timedelta(hours=101)) is False
    assert chamado.fechar_sem_resposta(OITO + timedelta(hours=102)) is True
