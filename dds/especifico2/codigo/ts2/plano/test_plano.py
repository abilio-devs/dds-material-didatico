from conferir_plano import esquecidos, estouradas, risco, sem_missao


def plano(**mudancas):
    base = {
        "fator": 1.25, "equipes": {"segunda": 40, "quarta": 40},
        "itens": [{"requisito": "RF01", "probabilidade": 1, "impacto": 2, "porque": "x"},
                  {"requisito": "RF02", "probabilidade": 3, "impacto": 3, "porque": "x"}],
        "fora": [{"requisito": "RF08", "motivo": "não existe na 1.0"}],
        "missoes": [], "entrada": [], "saida": []}
    return {**base, **mudancas}


def missao(equipe, minutos, *requisitos):
    return {"id": "M", "equipe": equipe, "minutos": minutos, "requisitos": list(requisitos), "missao": "x"}


def test_risco_multiplica():
    assert risco({"probabilidade": 2, "impacto": 3}) == 6


def test_esquecido_nao_entrou_nem_saiu():
    requisitos = {"RF01": "", "RF02": "", "RF03": "", "RF08": ""}
    assert esquecidos(requisitos, plano()) == ["RF03"]


def test_sem_missao_vem_do_maior_risco():
    assert sem_missao(plano()) == ["RF02", "RF01"]


def test_uma_missao_pode_cobrir_varios():
    assert sem_missao(plano(missoes=[missao("segunda", 20, "RF01", "RF02")])) == []


def test_o_fator_entra_na_conta():
    cheio = plano(missoes=[missao("segunda", 20, "RF01"), missao("segunda", 20, "RF02"), missao("quarta", 32, "RF02")])
    assert estouradas(cheio) == {"segunda": 10}
