"""Os critérios de aceite do MD2 escritos como testes.

Rode por passo: python -m pytest test_helpdesk.py -k passo3
"""
from datetime import datetime, timedelta

import pytest

import helpdesk as hd

OITO = datetime(2027, 3, 8, 8, 0)


def horas(quantas):
    """Um horário tantas horas depois das 8h."""
    return OITO + timedelta(hours=quantas)


def novo(prioridade="alta"):
    """Um chamado aberto às 8h."""
    denise = hd.Solicitante("Denise", "Professores")
    return hd.Chamado(1, denise, "Lab 2", prioridade, OITO)


def fechado():
    """Um chamado que fechou às 10h, com a confirmação de quem abriu."""
    chamado = novo()
    carla = hd.Tecnico("T03", "Carla")
    chamado.assumir(carla)
    chamado.resolver(carla, horas(1))
    chamado.confirmar(horas(2))
    return chamado


def test_passo2_cada_objeto_tem_os_seus_dados():
    um, outro = novo("alta"), novo("baixa")
    assert (um.prioridade, outro.prioridade) == ("alta", "baixa")
    assert um.situacao == "aberto"


def test_passo2_prioridade_desconhecida():
    with pytest.raises(ValueError):
        novo("urgente")


@pytest.mark.parametrize("prioridade, prazo", [("alta", 2), ("média", 24), ("baixa", 120)])
def test_passo3_vencimento_rf02(prioridade, prazo):
    assert novo(prioridade).vencimento() == horas(prazo)


def test_passo3_atrasado_no_limite():
    assert novo().atrasado(horas(2)) is False
    assert novo().atrasado(horas(2.5)) is True


def test_passo4_so_tecnico_resolve_rf04():
    chamado = novo()
    chamado.assumir(hd.Tecnico("T03", "Carla"))
    with pytest.raises(ValueError):
        chamado.resolver(chamado.solicitante, horas(1))
    assert chamado.situacao == "em atendimento"


def test_passo4_situacao_nao_se_muda_por_fora():
    with pytest.raises(AttributeError):
        novo().situacao = "resolvidoo"


def test_passo4_nao_assume_duas_vezes_rf03():
    chamado = novo()
    chamado.assumir(hd.Tecnico("T03", "Carla"))
    with pytest.raises(ValueError):
        chamado.assumir(hd.Tecnico("T05", "Bruno"))
    assert chamado.tecnico.nome == "Carla"


@pytest.mark.parametrize("depois, fechou", [(71, False), (72, True)])
def test_passo5_fecha_sem_resposta_rf05(depois, fechou):
    chamado = novo()
    carla = hd.Tecnico("T03", "Carla")
    chamado.assumir(carla)
    chamado.resolver(carla, OITO)
    assert chamado.fechar_sem_resposta(horas(depois)) is fechou
    assert chamado.situacao == ("fechado" if fechou else "resolvido")


def test_passo5_reabre_com_120_horas_rf06():
    chamado = fechado()
    chamado.reabrir("Caiu de novo", horas(2 + 120))
    assert (chamado.situacao, chamado.numero) == ("aberto", 1)


def test_passo5_nao_reabre_com_121_horas_rf06():
    chamado = fechado()
    with pytest.raises(ValueError):
        chamado.reabrir("Caiu de novo", horas(2 + 121))
    assert chamado.situacao == "fechado"


def test_passo7_reabrir_guarda_o_motivo():
    chamado = fechado()
    chamado.reabrir("Caiu de novo", horas(3))
    assert chamado.comentarios[-1].texto == "Caiu de novo"


def test_passo7_pedido_repetido_vira_comentario_rf09():
    desk, denise = hd.HelpDesk(), hd.Solicitante("Denise", "Professores")
    pc12 = hd.Equipamento("PC-12", "computador")
    um = desk.abrir(denise, "Lab 2", "Não liga", "média", OITO, pc12)
    outro = desk.abrir(denise, "Lab 2", "Continua sem ligar", "média", horas(1), pc12)
    assert um is outro
    assert (len(desk.chamados), len(um.comentarios)) == (1, 2)


def test_passo7_atrasados():
    desk, denise = hd.HelpDesk(), hd.Solicitante("Denise", "Professores")
    desk.abrir(denise, "Lab 2", "Sem internet", "alta", OITO)
    desk.abrir(denise, "204", "Mouse ruim", "baixa", OITO)
    assert [c.numero for c in desk.atrasados(horas(5))] == [1]
