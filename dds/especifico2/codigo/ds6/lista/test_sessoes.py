from sessoes import DURACAO, Sessoes


def test_quem_entra_e_reconhecido():
    sessoes = Sessoes()
    codigo = sessoes.entrar("bia", 0)
    assert sessoes.quem(codigo, 10) == "bia"
    assert sessoes.quem("codigo-inventado", 10) is None


def test_ninguem_adivinha_o_codigo_do_vizinho():
    sessoes = Sessoes()
    codigos = [sessoes.entrar("bia", 0) for _ in range(100)]
    assert len(set(codigos)) == 100
    assert all(len(codigo) >= 32 for codigo in codigos)
    assert codigos != sorted(codigos)


def test_parada_demais_a_sessao_acaba():
    sessoes = Sessoes()
    codigo = sessoes.entrar("bia", 0)
    assert sessoes.quem(codigo, DURACAO + 1) is None
    assert sessoes.quem(codigo, DURACAO + 2) is None


def test_quem_usa_renova_o_prazo():
    sessoes = Sessoes()
    codigo = sessoes.entrar("bia", 0)
    assert sessoes.quem(codigo, DURACAO - 1) == "bia"
    assert sessoes.quem(codigo, DURACAO + 100) == "bia"


def test_sair_encerra_de_verdade():
    sessoes = Sessoes()
    codigo = sessoes.entrar("bia", 0)
    sessoes.sair(codigo)
    assert sessoes.quem(codigo, 1) is None
