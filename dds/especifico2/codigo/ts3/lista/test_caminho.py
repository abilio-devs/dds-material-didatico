from caminho import caminho

PORTA = {
    "FECHADA": {"abrir": "ABERTA", "trancar": "TRANCADA"},
    "ABERTA": {"fechar": "FECHADA"},
    "TRANCADA": {"destrancar": "FECHADA"},
}


def test_ja_esta_la():
    assert caminho(PORTA, "ABERTA", "ABERTA") == []


def test_um_passo():
    assert caminho(PORTA, "FECHADA", "ABERTA") == ["abrir"]


def test_o_mais_curto():
    assert caminho(PORTA, "TRANCADA", "ABERTA") == ["destrancar", "abrir"]


def test_sem_caminho():
    assert caminho({"QUEBRADO": {}, "NOVO": {"cair": "QUEBRADO"}}, "QUEBRADO", "NOVO") is None
