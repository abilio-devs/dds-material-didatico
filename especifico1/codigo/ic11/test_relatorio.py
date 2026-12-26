from banco import abrir_banco
from relatorio import por_hora

HORA = 1800997200      # uma hora cheia


def banco_com(*leituras):
    banco = abrir_banco(":memory:")
    for seq, (sala, temp, qualidade, medido_em) in enumerate(leituras, 1):
        banco.execute("INSERT INTO leituras VALUES ('e', 1, ?, ?, ?, ?, ?, ?)", (seq, sala, temp, qualidade, medido_em, HORA + 9999))
    return banco


def test_separa_por_hora_da_medida():
    banco = banco_com(("Lab 2", 25, "boa", HORA), ("Lab 2", 27, "boa", HORA + 3599), ("Lab 2", 24, "boa", HORA + 3600))
    assert por_hora(banco) == [("Lab 2", HORA, 2, 27, 0), ("Lab 2", HORA + 3600, 1, 24, 0)]


def test_suspeita_conta_e_nao_vira_a_maior():
    assert por_hora(banco_com(("Lab 2", 25, "boa", HORA), ("Lab 2", 99, "suspeita", HORA))) == [("Lab 2", HORA, 2, 25, 1)]


def test_sem_hora_fica_fora():
    assert por_hora(banco_com(("Lab 2", 25, "boa", None))) == []


def test_salas_separadas():
    assert [linha[0] for linha in por_hora(banco_com(("Lab 9", 25, "boa", HORA), ("Lab 1", 26, "boa", HORA)))] == ["Lab 1", "Lab 9"]
