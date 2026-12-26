from vigia import Vigia

AGORA = 1801000000


def leitura(temp, qualidade="boa", idade=5):
    return {"temp_c": temp, "qualidade": qualidade, "medido_em": None if idade is None else AGORA - idade}


def passar(*leituras):
    vigia = Vigia()
    return [vigia.olhar(uma, AGORA) for uma in leituras]


def test_so_na_terceira_seguida():
    assert passar(leitura(28), leitura(29), leitura(28.5)) == [None, None, "abrir"]
    assert passar(leitura(29), leitura(27), leitura(29), leitura(29)) == [None] * 4


def test_avisa_uma_vez_so():
    assert passar(*[leitura(30)] * 6).count("abrir") == 1


def test_normaliza_na_volta_e_pode_abrir_de_novo():
    quente, meio, fria = leitura(30), leitura(27), leitura(26)
    assert passar(quente, quente, quente, meio, fria, fria) == [None, None, "abrir", None, "normalizou", None]
    assert passar(*[quente] * 3, fria, *[quente] * 3).count("abrir") == 2


def test_suspeita_nao_conta_e_nao_zera():
    quente = leitura(30)
    assert passar(*[leitura(30, "suspeita")] * 5) == [None] * 5
    assert passar(quente, quente, leitura(20, "suspeita"), quente)[-1] == "abrir"


def test_velha_ou_sem_hora_nao_dispara():
    assert passar(*[leitura(30, idade=601)] * 3) == [None] * 3
    assert passar(*[leitura(30, idade=None)] * 3) == [None] * 3
    assert passar(*[leitura(30, idade=600)] * 3)[-1] == "abrir"
