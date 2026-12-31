from voltou import dias_entre, voltaram

IMPRESSORA = ("Secretaria", "impressora")


def test_dias_entre_dois_meses():
    assert dias_entre("2027-10-30", "2027-11-02") == 3


def test_voltou_tres_dias_depois():
    assert voltaram([("2027-10-18", *IMPRESSORA), ("2027-10-21", *IMPRESSORA)]) == {IMPRESSORA: 1}


def test_a_outra_sala_nao_conta():
    assert voltaram([("2027-10-18", *IMPRESSORA), ("2027-10-19", "Biblioteca", "impressora")]) == {}


def test_o_setimo_dia_ainda_conta():
    assert voltaram([("2027-10-18", *IMPRESSORA), ("2027-10-25", *IMPRESSORA)]) == {IMPRESSORA: 1}


def test_a_ordem_do_arquivo_nao_importa():
    assert voltaram([("2027-10-21", *IMPRESSORA), ("2027-10-01", *IMPRESSORA), ("2027-10-18", *IMPRESSORA)]) == {IMPRESSORA: 1}


def test_um_mes_depois_nao_e_volta():
    assert voltaram([("2027-10-18", *IMPRESSORA), ("2027-11-18", *IMPRESSORA)]) == {}
