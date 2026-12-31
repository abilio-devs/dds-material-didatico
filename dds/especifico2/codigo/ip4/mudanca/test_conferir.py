from conferir import balanco, diferencas, digital

BASE = {"numero": 7, "sala": "Sala 7", "problema": "O teclado não escreve o ç", "prioridade": "média",
        "aberto_em": "2027-04-19T07:50:00", "situacao": "ABERTO", "tecnico": None}
NADA = {"ficam": [], "mudam": {}}


def com(**mudancas):
    return {**BASE, **mudancas}


def test_a_digital_nao_liga_para_a_ordem_dos_campos():
    assert digital(BASE) == digital(dict(reversed(BASE.items())))
    assert len(digital(BASE)) == 12


def test_uma_cedilha_muda_a_digital():
    assert digital(BASE) != digital(com(problema="O teclado não escreve o c"))


def test_a_digital_ignora_o_que_so_a_velha_tem():
    assert digital(BASE) == digital(com(aparelho="teclado"))


def test_diferencas_na_ordem_dos_campos():
    assert diferencas(BASE, BASE) == []
    assert diferencas(BASE, com(tecnico="T07", sala="Sala 3")) == ["sala", "tecnico"]


def test_tudo_igual_nao_tem_surpresa():
    assert balanco([BASE], [BASE], NADA) == []


def test_um_perdido():
    assert balanco([BASE, com(numero=8)], [BASE], NADA) == ["8: sumiu no caminho"]


def test_perdeu_um_e_repetiu_outro_a_conta_fecha_e_a_surpresa_aparece():
    assert balanco([BASE, com(numero=8)], [BASE, BASE], NADA) == ["7: aparece 2 vezes", "8: sumiu no caminho"]


def test_um_que_nao_veio_da_velha():
    assert balanco([BASE], [BASE, com(numero=9)], NADA) == ["9: não estava na velha"]


def test_o_combinado_nao_e_surpresa():
    combinado = {"ficam": [8], "mudam": {"7": ["situacao"]}}
    assert balanco([BASE, com(numero=8)], [com(situacao="RESOLVIDO")], combinado) == []


def test_mudou_mais_do_que_o_combinado():
    combinado = {"ficam": [], "mudam": {"7": ["situacao"]}}
    assert balanco([BASE], [com(situacao="RESOLVIDO", sala="Sala 3")], combinado) == ["7: mudou sala"]


def test_era_para_ficar_e_foi():
    assert balanco([BASE], [BASE], {"ficam": [7], "mudam": {}}) == ["7: era para ficar, e foi"]
