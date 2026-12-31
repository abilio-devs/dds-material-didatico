from resumo import abertos, idade, media

SEMANA = [("D1", 0, 0), ("D2", 1, 5), ("D3", 2, None)]


def test_fechado_no_dia_zero_esta_fechado():
    assert abertos(SEMANA) == ["D3"]


def test_idade_de_quem_ja_fechou_nao_cresce():
    assert idade(1, 5, hoje=20) == 4


def test_idade_de_quem_esta_aberto():
    assert idade(2, None, hoje=20) == 18


def test_media_so_dos_fechados():
    assert media(SEMANA) == 2


def test_sem_nenhum_fechado():
    assert media([("D3", 2, None)]) is None
