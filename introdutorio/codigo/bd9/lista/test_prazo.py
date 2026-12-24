"""Testes do exercício 14 (rode: pytest lista). Não mude este arquivo."""
from datetime import datetime

import pytest

from prazo import classificar_prazo, situacao


@pytest.mark.parametrize(("horas", "prazo", "esperado"), [
    (1, 2, "no prazo"),
    (1.5, 2, "no prazo"),       # exatamente 3/4: ainda no prazo
    (1.6, 2, "atenção"),
    (2, 2, "atenção"),          # exatamente o prazo: ainda não atrasou
    (2.1, 2, "atrasado"),
    (100, 120, "atenção"),
])
def test_classificar_prazo(horas, prazo, esperado):
    assert classificar_prazo(horas, prazo) == esperado


def chamado(nivel, abertura, status="aberto"):
    return {"status": status, "nivel_prioridade": nivel, "data_abertura": abertura}


AGORA = datetime(2026, 12, 18, 9, 10)   # a manhã do Passo 2 do livro


def test_situacao_igual_ao_banco():
    # os mesmos chamados do banco do livro, com a mesma resposta da fn_situacao_chamado
    assert situacao(chamado("alta", datetime(2026, 12, 18, 7, 35)), AGORA) == "atenção"     # 80
    assert situacao(chamado("média", datetime(2026, 12, 17, 16, 45)), AGORA) == "no prazo"  # 79
    assert situacao(chamado("baixa", datetime(2026, 12, 15, 15, 0)), AGORA) == "no prazo"   # 75
    assert situacao(chamado("alta", datetime(2026, 12, 17, 8, 5)), AGORA) == "atrasado"     # 78


def test_fechado():
    assert situacao(chamado("alta", datetime(2026, 9, 1, 8, 0), "fechado"), AGORA) == "fechado"


def test_prioridade_desconhecida():
    with pytest.raises(ValueError):
        situacao(chamado("urgente", datetime(2026, 12, 18, 8, 0)), AGORA)


def test_nao_muda_o_chamado():
    original = chamado("média", datetime(2026, 12, 17, 16, 45))
    copia = dict(original)
    situacao(original, AGORA)
    assert original == copia
