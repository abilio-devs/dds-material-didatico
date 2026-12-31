"""As imagens do manual existem e têm descrição? conferir(texto, arquivos) devolve uma frase por problema."""
from imagens import conferir


def test_sem_imagens():
    assert conferir("Só texto.", []) == []


def test_tudo_certo():
    assert conferir("![A tela da fila](fila.png)", ["fila.png"]) == []


def test_sem_descricao():
    assert conferir("![](fila.png)", ["fila.png"]) == ["fila.png: falta a descrição"]


def test_o_arquivo_nao_existe():
    assert conferir("![A fila](flia.png)", ["fila.png"]) == ["flia.png: o arquivo não existe", "fila.png: ninguém usa"]


def test_descricao_que_nao_descreve():
    assert conferir("![imagem](a.png) ![Print](b.png)", ["a.png", "b.png"]) == [
        "a.png: a descrição não descreve", "b.png: a descrição não descreve"]


def test_na_ordem_do_texto():
    assert conferir("![](b.png)\n![](a.png)", ["a.png", "b.png"]) == ["b.png: falta a descrição", "a.png: falta a descrição"]
