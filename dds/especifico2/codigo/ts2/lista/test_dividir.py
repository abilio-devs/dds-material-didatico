from dividir import dividir


def test_a_maior_vai_para_quem_tem_menos():
    # 30 para A, 20 para B, 15 para B, que tem menos, e 5 para A
    assert dividir({"M1": 20, "M2": 30, "M3": 15, "M4": 5}, ["A", "B"]) == {"A": ["M2", "M4"], "B": ["M1", "M3"]}


def test_empate_fica_com_a_primeira_equipe():
    assert dividir({"M1": 10}, ["A", "B"]) == {"A": ["M1"], "B": []}


def test_ninguem_se_perde():
    missoes = {f"M{i}": i for i in range(1, 20)}
    divisao = dividir(missoes, ["A", "B", "C"])
    assert sorted(m for lista in divisao.values() for m in lista) == sorted(missoes)


def test_sem_missao_todas_as_equipes_aparecem():
    assert dividir({}, ["A", "B"]) == {"A": [], "B": []}
