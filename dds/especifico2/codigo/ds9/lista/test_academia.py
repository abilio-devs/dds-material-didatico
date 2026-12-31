from academia import mostrar

FICHA = {"conta": 7, "nome": "Rita", "treino": "perna", "telefone": "(00) 90000-0007"}


def test_a_dona_ve_a_ficha_inteira():
    assert mostrar({"conta": 7, "nome": "Rita", "papel": "aluno"}, FICHA) == FICHA


def test_outra_pessoa_com_o_mesmo_nome_nao_ve():
    assert mostrar({"conta": 9, "nome": "Rita", "papel": "aluno"}, FICHA) is None


def test_quem_da_aula_ve_o_treino_sem_o_telefone():
    visto = mostrar({"conta": 1, "nome": "Leo", "papel": "instrutor"}, FICHA)
    assert visto == {"conta": 7, "nome": "Rita", "treino": "perna"}


def test_papel_que_ninguem_conhece_nao_ve_nada():
    assert mostrar({"conta": 3, "nome": "Gil", "papel": "visitante"}, FICHA) is None


def test_a_ficha_guardada_nao_perde_o_telefone():
    mostrar({"conta": 1, "nome": "Leo", "papel": "instrutor"}, FICHA)
    assert FICHA["telefone"] == "(00) 90000-0007"
