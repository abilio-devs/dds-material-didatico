from arquivo import carregar_fila, salvar_fila


def test_salvar_e_carregar_devolve_a_mesma_fila(tmp_path):
    caminho = tmp_path / "chamados.csv"
    fila = [{"numero": 7, "descricao": "Mouse, teclado e cabo", "sala": "204",
             "prioridade": "baixa", "prazo": 120}]
    salvar_fila(fila, caminho)
    assert carregar_fila(caminho) == fila


def test_arquivo_que_nao_existe_devolve_fila_vazia(tmp_path):
    assert carregar_fila(tmp_path / "nao_existe.csv") == []
