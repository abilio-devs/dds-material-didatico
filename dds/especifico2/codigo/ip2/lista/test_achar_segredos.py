from achar_segredos import linhas_suspeitas


def test_a_primeira_linha_e_a_um():
    assert linhas_suspeitas("senha=abacaxi-77") == [1]


def test_acha_no_meio_da_linha():
    assert linhas_suspeitas("url=x\nString senha = abacaxi-77") == [2]


def test_maiuscula_tambem_conta():
    assert linhas_suspeitas("BANCO_SENHA=abacaxi-77\nPassword = kiwi-12") == [1, 2]


def test_ler_do_ambiente_nao_e_vazamento():
    assert linhas_suspeitas('senha = os.environ["BANCO_SENHA"]\nsenha = System.getenv("X")') == []


def test_texto_inocente():
    assert linhas_suspeitas("Troque a senha todo mês.\nsenha=") == []
