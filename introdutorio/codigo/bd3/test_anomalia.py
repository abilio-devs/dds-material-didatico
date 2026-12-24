"""A anomalia de atualização aparece na planilha e some no banco normalizado.

Rode: pytest test_anomalia.py -v
"""
import anomalia


def test_planilha_fica_com_dois_emails_da_denise():
    con = anomalia.banco_planilha()
    anomalia.corrigir_na_planilha(con)
    assert len(anomalia.emails_da_denise_planilha(con)) == 2  # o banco discorda de si mesmo


def test_normalizado_fica_com_um_email_da_denise():
    con = anomalia.banco_normalizado()
    anomalia.corrigir_no_normalizado(con)
    assert anomalia.emails_da_denise_normalizado(con) == [(anomalia.NOVO_EMAIL, 6)]


def test_planilha_perde_a_lia_ao_apagar_o_chamado():
    assert anomalia.email_da_lia_planilha(anomalia.banco_planilha()) == []


def test_normalizado_guarda_a_lia_sem_chamado():
    assert len(anomalia.email_da_lia_normalizado(anomalia.banco_normalizado())) == 1
