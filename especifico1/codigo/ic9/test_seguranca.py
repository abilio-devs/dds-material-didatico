from seguranca import Trava, velocidade


def test_velocidade():
    assert [velocidade(d) for d in (0.2, 0.5, 1.4, 1.5, 9)] == [0, 0.25, 0.25, 1, 1]


def test_sem_medida_para():
    assert velocidade(None) == 0


def test_liga_parado_e_so_anda_com_rearme():
    t = Trava()
    t.olhar(True, True)
    assert t.parado
    assert t.rearmar(True, True) and not t.parado


def test_nao_volta_sozinho():
    t = Trava()
    t.rearmar(True, True)
    t.olhar(True, False)
    t.olhar(True, True)             # a pessoa saiu da área
    assert t.parado and t.motivo == "area"


def test_nao_rearma_com_problema():
    t = Trava()
    assert not t.rearmar(False, True) and not t.rearmar(True, False)
    assert t.parado


def test_emergencia_ganha_e_o_motivo_fica():
    t = Trava()
    t.rearmar(True, True)
    t.olhar(False, False)
    assert t.motivo == "emergencia"
    t.olhar(True, False)
    assert t.motivo == "emergencia"
