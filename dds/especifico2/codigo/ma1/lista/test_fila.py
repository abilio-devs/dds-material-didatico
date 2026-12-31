from fila import abertos, estourados, por_nivel, proximo


def chamado(numero, prioridade="média", vence=100, situacao="novo", nivel=1):
    return {"numero": numero, "prioridade": prioridade, "vence": vence, "situacao": situacao, "nivel": nivel}


FILA = [chamado(1, "baixa", 50), chamado(2, "média", 90), chamado(3, "alta", 200, "resolvido"),
        chamado(4, "alta", 80, "em atendimento", 2), chamado(5, "média", 60, nivel=2), chamado(6, "alta", 10, "fechado"),
        chamado(7, "alta", 5, "aguardando")]


def test_resolvido_nao_da_mais_trabalho():
    assert [c["numero"] for c in abertos(FILA)] == [1, 2, 4, 5, 7]


def test_a_alta_vem_primeiro():
    assert proximo(FILA) == 4


def test_no_empate_o_que_vence_antes():
    assert proximo([FILA[0], FILA[1], FILA[4]]) == 5


def test_sem_ninguem_na_fila():
    assert proximo([FILA[5]]) is None


def test_quem_passou_do_prazo():
    assert estourados(FILA, 85) == [1, 4, 5]


def test_quantos_em_cada_nivel():
    assert por_nivel(FILA) == {1: 3, 2: 2}
