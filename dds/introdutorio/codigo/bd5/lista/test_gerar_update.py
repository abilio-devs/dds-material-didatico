"""Testes do exercício 12. Rode dentro da pasta lista: pytest test_gerar_update.py"""
import json

from gerar_update import comando_update, texto_sql


def test_texto_sql_poe_aspas_simples():
    assert texto_sql("P-204-03") == "'P-204-03'"


def test_texto_sql_dobra_a_aspa_de_dentro():
    assert texto_sql("can't open") == "'can''t open'"


def test_comando_update_simples():
    assert comando_update(901, {"componente": "teclado"}) == \
        "UPDATE chamado SET detalhes_tecnicos = '{\"componente\": \"teclado\"}' WHERE numero = 901;"


def test_comando_update_mantem_acento_lista_e_false():
    comando = comando_update(902, {"garantia": False, "testes": ["tomada"], "sintoma": "can't print, não liga"})
    assert comando.startswith("UPDATE chamado SET detalhes_tecnicos = '")
    assert comando.endswith(" WHERE numero = 902;")
    assert '"garantia": false' in comando            # False do Python vira false do JSON
    assert "can''t print, não liga" in comando        # aspa dobrada e acento mantido
    json_do_meio = comando.split("detalhes_tecnicos = '")[1].split("' WHERE")[0].replace("''", "'")
    assert json.loads(json_do_meio)["testes"] == ["tomada"]
