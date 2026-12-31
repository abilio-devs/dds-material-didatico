from defeitos import passo_errado, pode_sair, reaberto


def defeito(gravidade, historico):
    return {"id": "D1", "gravidade": gravidade, "historico": historico}


def test_a_vida_inteira_e_permitida():
    assert passo_errado(["novo", "aceito", "em conserto", "conferir", "fechado"]) is None


def test_ninguem_fecha_sem_conferir():
    assert passo_errado(["novo", "aceito", "em conserto", "fechado"]) == ("em conserto", "fechado")


def test_o_que_volta_conta_uma_vez_cada():
    vida = ["novo", "aceito", "em conserto", "conferir", "aceito", "em conserto", "conferir", "fechado", "aceito"]
    assert passo_errado(vida) is None
    assert reaberto(vida) == 2


def test_impede_aberto_barra_a_versao():
    assert not pode_sair([defeito("impede", "novo>aceito"), defeito("detalhe", "novo")])


def test_repetido_e_fechado_nao_barram():
    assert pode_sair([defeito("impede", "novo>repetido"), defeito("impede", "novo>aceito>em conserto>conferir>fechado"),
                      defeito("atrapalha", "novo>aceito")])
