from no_ar import disponibilidade, maior_queda, respondeu

BOA, LENTA, ERRO, MUDA = (200, 0.3), (200, 40), (503, 0.2), (0, 30)


def test_o_que_conta_como_no_ar():
    assert respondeu(BOA)
    assert respondeu((200, 5))
    assert not respondeu(LENTA)
    assert not respondeu(ERRO)


def test_tres_de_quatro():
    assert disponibilidade([BOA, BOA, BOA, MUDA]) == 75.0


def test_sem_visitas_nao_ha_resposta():
    assert disponibilidade([]) is None


def test_a_maior_queda_no_meio():
    assert maior_queda([BOA, ERRO, BOA, MUDA, MUDA, BOA]) == 2


def test_a_queda_que_ainda_nao_acabou():
    assert maior_queda([BOA, ERRO, BOA, MUDA, MUDA, MUDA]) == 3
