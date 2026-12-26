from banco import abrir_banco
from caixa import entregar, guardar


def caixa_com(*salas):
    banco = abrir_banco(":memory:")
    for sala in salas:
        guardar(banco, sala, "29,1 °C")
    return banco


def situacoes(banco):
    return [linha[0] for linha in banco.execute("SELECT situacao FROM saida ORDER BY id")]


def sem_rede(sala, valor):
    raise ConnectionRefusedError("desligado")


def test_entrega_na_ordem():
    banco, vistos = caixa_com("Lab 1", "Lab 2"), []
    assert entregar(banco, lambda sala, valor: vistos.append(sala) or 201) == 2
    assert vistos == ["Lab 1", "Lab 2"] and situacoes(banco) == ["entregue", "entregue"]


def test_ja_existia_tambem_e_entregue():
    banco = caixa_com("Lab 1")
    assert entregar(banco, lambda sala, valor: 200) == 1 and situacoes(banco) == ["entregue"]


def test_helpdesk_desligado_fica_para_depois():
    banco = caixa_com("Lab 1", "Lab 2")
    assert entregar(banco, sem_rede) == 0 and situacoes(banco) == ["espera", "espera"]
    assert entregar(banco, lambda sala, valor: 201) == 2


def test_erro_do_servidor_fica_para_depois():
    banco = caixa_com("Lab 1")
    assert entregar(banco, lambda sala, valor: 503) == 0 and situacoes(banco) == ["espera"]


def test_recusado_nao_tranca_a_fila():
    banco = caixa_com("", "Lab 2")
    assert entregar(banco, lambda sala, valor: 201 if sala else 400) == 1
    assert situacoes(banco) == ["recusado", "entregue"]


def test_entregue_nao_vai_duas_vezes():
    banco, vistos = caixa_com("Lab 1"), []
    for _ in range(2):
        entregar(banco, lambda sala, valor: vistos.append(sala) or 201)
    assert vistos == ["Lab 1"]
