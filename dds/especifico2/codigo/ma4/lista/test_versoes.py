from versoes import afetada, mais_nova, partes, tamanho_do_salto


def test_as_partes_sao_numeros():
    assert partes("v1.10.2") == (1, 10, 2)


def test_dez_vem_depois_de_nove():
    assert mais_nova("1.10.0", "1.9.9") == "1.10.0"


def test_a_ordem_dos_dois_nao_importa():
    assert mais_nova("2.0.0", "2.0.1") == mais_nova("2.0.1", "2.0.0") == "2.0.1"


def test_o_salto_grande_ganha_do_pequeno():
    assert tamanho_do_salto("1.30.1", "4.4.0") == "quebra"


def test_conserto_e_novidade():
    assert [tamanho_do_salto("1.2.5", x) for x in ("1.2.8", "1.3.0", "1.2.5")] == ["conserto", "novidade", "nenhum"]


def test_a_versao_corrigida_nao_e_afetada():
    assert [afetada(v, "1.0.0", "1.2.6") for v in ("0.9.0", "1.2.5", "1.2.6")] == [False, True, False]
