from numeros import buracos, proximo, repetidos


def test_o_proximo_vem_depois_do_maior():
    assert proximo([1, 2, 5]) == 6


def test_sem_nenhum_comeca_em_um():
    assert proximo([]) == 1


def test_buracos_entre_o_menor_e_o_maior():
    assert buracos([10, 11, 14]) == [12, 13]


def test_sem_nenhum_nao_ha_buraco():
    assert buracos([]) == []


def test_cada_repetido_uma_vez():
    assert repetidos([9, 7, 7, 9, 9, 1]) == [7, 9]
