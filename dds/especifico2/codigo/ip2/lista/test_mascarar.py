"""O diário é lido por muita gente. O `mascarar` cobre os segredos antes de escrever."""
from mascarar import mascarar


def test_cobre_a_senha_do_endereco():
    assert mascarar("conectando a jdbc:postgresql://casa/banco?user=dona&password=kiwi-12&ssl=1") == \
        "conectando a jdbc:postgresql://casa/banco?user=dona&password=***&ssl=1"


def test_cobre_em_portugues_e_em_maiuscula():
    assert mascarar("BANCO_SENHA=kiwi-12 PORT=8080") == "BANCO_SENHA=*** PORT=8080"


def test_cobre_o_cabecalho_do_porteiro():
    assert mascarar("Authorization: Basic cGlsb3RvOmtpd2k=") == "Authorization: Basic ***"


def test_nao_conta_o_tamanho_da_senha():
    assert mascarar("senha=a") == mascarar("senha=abacaxi-com-gelo")


def test_o_que_nao_e_segredo_fica():
    assert mascarar("chamado 41 aberto na sala 12") == "chamado 41 aberto na sala 12"
