"""Testes do exercício 16. Rode, dentro da pasta lista/: pytest test_csv_para_insert.py"""
from csv_para_insert import comando_insert, ler_csv, texto_sql, valores


def test_texto_sql_dobra_a_aspa():
    assert texto_sql("204") == "'204'"
    assert texto_sql("prof. D'Ávila") == "'prof. D''Ávila'"


def test_valores_numero_sem_aspas():
    chamado = {"descricao": "Mouse sem pilha", "sala": "204", "prioridade": "baixa", "id_usuario": "1"}
    assert valores(chamado) == "('Mouse sem pilha', '204', 'baixa', 1)"


def test_comando_insert_com_o_csv_do_balcao():
    comando = comando_insert(ler_csv("balcao.csv"))
    assert comando.startswith("INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario) VALUES")
    assert comando.endswith("RETURNING numero;")
    assert comando.count("),") == 4          # 5 linhas, separadas por 4 vírgulas
    assert "'Cabo HDMI curto, não alcança a mesa'" in comando
    assert "D''Ávila" in comando


def test_lista_vazia():
    assert comando_insert([]) is None
