from gerar_dados import instante, montar, texto

CHAMADO = {"numero": "104", "sala": "105", "problema": "A caixa d'água vazou", "prioridade": "alta",
           "situacao": "ABERTO", "horas_aberto": "3", "horas_resolvido": "", "tecnico": "", "para_que": "RF02"}


def test_texto_comum():
    assert texto("Lab 2") == "'Lab 2'"


def test_aspa_de_dentro_e_dobrada():
    assert texto("d'água") == "'d''água'"


def test_vazio_vira_null():
    assert texto("") == "NULL"
    assert instante("") == "NULL"


def test_instante_conta_para_tras():
    assert instante("3") == "(now() AT TIME ZONE 'America/Sao_Paulo') - INTERVAL '3 hours'"


def test_o_arquivo_se_protege_e_continua_a_numeracao():
    sql = montar([CHAMADO])
    assert sql.index("RAISE EXCEPTION") < sql.index("TRUNCATE")
    assert "RESTART WITH 105;" in sql
