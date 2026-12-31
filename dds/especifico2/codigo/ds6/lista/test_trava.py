from trava import Trava


def errar(trava, usuario, vezes, agora=0):
    for _ in range(vezes):
        trava.errou(usuario, agora)


def test_quem_nunca_errou_pode_tentar():
    assert Trava(5, 60).pode("ana", 0) is True


def test_no_limite_a_trava_fecha():
    trava = Trava(5, 60)
    errar(trava, "ana", 4)
    assert trava.pode("ana", 0) is True
    errar(trava, "ana", 1)
    assert trava.pode("ana", 0) is False


def test_depois_da_espera_abre_e_a_conta_recomeca():
    trava = Trava(5, 60)
    errar(trava, "ana", 5)
    assert trava.pode("ana", 59) is False
    assert trava.pode("ana", 60) is True
    errar(trava, "ana", 1, agora=61)
    assert trava.pode("ana", 61) is True


def test_acertar_zera_a_conta():
    trava = Trava(5, 60)
    errar(trava, "ana", 4)
    trava.acertou("ana")
    errar(trava, "ana", 4)
    assert trava.pode("ana", 0) is True


def test_o_erro_de_uma_pessoa_nao_trava_a_outra():
    trava = Trava(5, 60)
    errar(trava, "ana", 5)
    assert trava.pode("bruno", 0) is True
