from placar import onde_travou, porcentagem, precisa_repetir, sozinhas

TURMA = [(True, 0), (True, 2), (False, 0), (True, 0), (False, 3)]


def test_concluir_com_ajuda_nao_e_sozinha():
    assert sozinhas(TURMA) == 2


def test_porcentagem():
    assert porcentagem(2, 5) == 40


def test_sem_ninguem_nao_ha_porcentagem():
    assert porcentagem(0, 0) is None


def test_na_meta_nao_repete():
    assert not precisa_repetir([(True, 0)] * 4 + [(False, 1)])


def test_abaixo_da_meta_repete():
    assert precisa_repetir(TURMA)


def test_o_passo_que_mais_parou_gente():
    assert onde_travou([5, 2, 4, 4]) == 4
    assert onde_travou([5, 5, 2, 2, 7]) == 2
