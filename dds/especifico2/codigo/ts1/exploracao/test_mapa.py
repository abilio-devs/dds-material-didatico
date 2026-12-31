from mapa import AREAS, TIPOS, incompletos, sem_olhar


def achado(**mudancas):
    return {"id": "A1", "area": "fila", "tipo": "funcional", "passos": "Abri a fila",
            "esperado": "A mais urgente primeiro", "aconteceu": "A mais antiga primeiro",
            "fonte": "MANUAL", **mudancas}


def test_achado_completo_nao_aparece():
    assert incompletos([achado()]) == []


def test_diz_qual_achado_e_qual_campo():
    lista = [achado(), achado(id="A2", esperado="  "), achado(id="A3", passos="", fonte="")]
    assert incompletos(lista) == ["A2: falta esperado", "A3: falta passos", "A3: falta fonte"]


def test_sem_sessao_falta_tudo():
    assert len(sem_olhar([])) == len(AREAS) * len(TIPOS)


def test_o_que_foi_olhado_sai_da_lista():
    sessoes = [{"area": "fila", "tipo": "celular", "minutos": "20"},
               {"area": "novo", "tipo": "segurança", "minutos": "0"}]
    faltam = sem_olhar(sessoes)
    assert ("fila", "celular") not in faltam
    assert ("novo", "segurança") in faltam
    assert faltam[0] == ("fila", "funcional")
