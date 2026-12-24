"""Exercício 14 da Lista do BD9: a mesma regra da fn_classificar_prazo, agora em Python.

Complete as duas funções (troque o raise NotImplementedError pelo seu código) e rode:
    pytest lista
Os testes usam os MESMOS casos do livro: se o Python e o banco dão respostas diferentes
para o mesmo chamado, um dos dois está errado.
"""
PRAZOS = {"alta": 2, "média": 24, "baixa": 120}   # o dicionário do LP10 (a tabela prioridade)


def classificar_prazo(horas, prazo):
    """Devolve 'atrasado' (passou do prazo), 'atenção' (passou de 3/4 do prazo) ou 'no prazo'."""
    raise NotImplementedError("complete o exercício 14")


def situacao(chamado, agora, prazos=PRAZOS):
    """Situação de um chamado (um dicionário com 'status', 'nivel_prioridade' e
    'data_abertura', uma datetime) na hora `agora`. Fechado devolve 'fechado'.
    Prioridade que não está em `prazos`: ValueError."""
    raise NotImplementedError("complete o exercício 14")

