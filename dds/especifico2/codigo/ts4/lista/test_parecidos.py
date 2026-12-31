from parecidos import palavras, parecidos


def test_palavras_com_mais_de_tres_letras():
    assert palavras("A Sala inteira, e o prazo") == {"sala", "inteira", "prazo"}


def test_duas_palavras_em_comum_sao_suspeitas():
    titulos = {"D1": "Prioridade média na sala inteira", "D2": "Cor do botão", "D3": "Sala inteira com prazo errado"}
    assert parecidos(titulos) == [("D1", "D3")]


def test_uma_so_palavra_nao_basta():
    assert parecidos({"D1": "Botão some", "D2": "Botão azul"}) == []


def test_cada_par_aparece_uma_vez():
    titulos = {"D1": "fila lenta demais", "D2": "fila muito lenta", "D3": "a fila está lenta"}
    assert parecidos(titulos) == [("D1", "D2"), ("D1", "D3"), ("D2", "D3")]
