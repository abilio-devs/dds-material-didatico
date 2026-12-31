from diario import limpar


def test_email_vira_a_primeira_letra():
    assert limpar("entrou rita@exemplo.com hoje") == "entrou r***@exemplo.com hoje"


def test_telefone_fica_so_com_o_fim():
    assert limpar("avisar (00) 90000-1234") == "avisar ***1234"


def test_limpa_tudo_o_que_aparecer():
    assert limpar("de ana@exemplo.com para leo@exemplo.com") == "de a***@exemplo.com para l***@exemplo.com"


def test_o_resto_continua_igual():
    assert limpar("chamado 41 assumido às 10:32") == "chamado 41 assumido às 10:32"
