from poucos import poucos_que_pesam


def test_dois_assuntos_somam_oitenta_por_cento():
    assert poucos_que_pesam({"impressora": 50, "lento": 30, "senha": 15, "cabo": 5}) == ["impressora", "lento"]


def test_o_que_passa_da_marca_entra():
    assert poucos_que_pesam({"a": 60, "b": 30, "c": 10}) == ["a", "b"]


def test_a_marca_pode_mudar():
    assert poucos_que_pesam({"a": 60, "b": 30, "c": 10}, marca=0.5) == ["a"]


def test_a_ordem_de_chegada_nao_importa():
    assert poucos_que_pesam({"c": 10, "a": 60, "b": 30}) == ["a", "b"]


def test_empate_vai_pela_letra():
    assert poucos_que_pesam({"b": 40, "a": 40, "c": 20}) == ["a", "b"]


def test_sem_nada_devolve_nada():
    assert poucos_que_pesam({}) == []
