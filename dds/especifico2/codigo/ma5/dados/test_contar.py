from contar import limpar, metade, minutos_por_assunto, por_aparelho


def linha(numero, sala="Lab 2", assunto="computador lento", minutos="20"):
    return {"numero": numero, "aberto_em": "2027-10-18 07:40", "sala": sala, "tipo": "incidente",
            "assunto": assunto, "minutos": minutos, "nivel": "1", "reaberto": "não", "atendente": "T1"}


def test_a_mesma_sala_escrita_de_tres_jeitos():
    ficam, _ = limpar([linha("1", "lab 2"), linha("2", "LAB 2"), linha("3", "Lab  2 ")])
    assert [c["sala"] for c in ficam] == ["Lab 2"] * 3


def test_o_que_sai_sai_com_motivo():
    ficam, saem = limpar([linha("1"), linha("1"), linha("2", assunto="TESTE do sistema"), linha("3", minutos="-6")])
    assert len(ficam) == 1
    assert saem == [("1", "repetido"), ("2", "teste"), ("3", "minutos impossíveis")]


def test_minutos_viram_numero_e_quem_atendeu_nao_entra():
    ficam, _ = limpar([linha("1")])
    assert ficam[0]["minutos"] == 20
    assert "atendente" not in ficam[0]


def test_a_metade_nao_se_assusta_com_um_caso_raro():
    assert metade([900, 5, 7]) == 7


def test_a_metade_de_uma_quantidade_par():
    assert metade([4, 1, 10, 6]) == 5


def test_poucos_aparelhos_e_muitos_chamados():
    chamados = [{"sala": "Sala 7"}] * 3 + [{"sala": "Lab 2"}] * 6
    assert por_aparelho(chamados, {"Lab 2": 24, "Sala 7": 2, "Sala 9": 2}) == {"Lab 2": 2.5, "Sala 7": 15.0, "Sala 9": 0.0}


def test_o_que_mais_aparece_nem_sempre_e_o_que_mais_custa():
    chamados = [{"assunto": "sem sinal", "minutos": 6}] * 5 + [{"assunto": "impressora", "minutos": 40}] * 2
    assert minutos_por_assunto(chamados) == [("impressora", 80), ("sem sinal", 30)]
