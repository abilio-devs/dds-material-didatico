import json
from collections import deque

from relatorio import exportar_json, resumo_por_prioridade

FILA = deque([
    {"numero": 1, "descricao": "Rede caiu", "sala": "204",
     "prioridade": "alta", "prazo": 2},
    {"numero": 2, "descricao": "Senha do portal", "sala": "105",
     "prioridade": "média", "prazo": 24},
    {"numero": 3, "descricao": "Projetor sem cor", "sala": "204",
     "prioridade": "alta", "prazo": 2},
])


def test_resumo_conta_cada_prioridade():
    assert resumo_por_prioridade(FILA) == {"alta": 2, "média": 1, "baixa": 0}


def test_resumo_da_fila_vazia_tem_zeros():
    assert resumo_por_prioridade([]) == {"alta": 0, "média": 0, "baixa": 0}


def test_exportar_json_grava_tudo(tmp_path):
    caminho = tmp_path / "saida.json"
    assert exportar_json(FILA, caminho) == 3
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    assert dados[1]["descricao"] == "Senha do portal"
