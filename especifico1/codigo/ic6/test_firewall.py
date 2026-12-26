from firewall import decide

REGRAS = [
    {"origem": "visitantes", "destino": "servidor", "porta": "qualquer", "acao": "nega"},
    {"origem": "qualquer", "destino": "servidor", "porta": "8080", "acao": "permite"},
]


def test_regra_que_serve():
    assert decide(REGRAS, "dispositivos", "servidor", 8080) == "permite"


def test_porta_errada():
    assert decide(REGRAS, "dispositivos", "servidor", 22) == "nega"


def test_vale_a_primeira():
    assert decide(REGRAS, "visitantes", "servidor", 8080) == "nega"


def test_a_ordem_muda_a_resposta():
    assert decide(REGRAS[::-1], "visitantes", "servidor", 8080) == "permite"


def test_sem_regra_nao_passa():
    assert decide([], "alunos", "internet", 443) == "nega"
