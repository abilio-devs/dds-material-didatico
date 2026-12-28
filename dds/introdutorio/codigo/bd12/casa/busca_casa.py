"""Para casa do BD12, Tarefa 2: uma busca por semelhança de bolso (Pydroid 3 ou computador).

Aqui o "modelo de embeddings" é um dicionário feito à mão: cada palavra conhecida tem um
vetor de 3 números, [vídeo, rede, energia]. O vetor de um texto é a SOMA dos vetores das
palavras conhecidas dele (as outras não contam). Complete as duas funções e rode:
    pytest casa          (no computador)   ou o test_casa.py no Pydroid 3
Só a biblioteca padrão.
"""
import math

PALAVRAS = {
    "projetor": [1.0, 0.0, 0.0], "datashow": [1.0, 0.0, 0.0], "imagem": [0.8, 0.0, 0.0],
    "tela": [0.6, 0.0, 0.1], "hdmi": [0.7, 0.1, 0.0],
    "internet": [0.0, 1.0, 0.0], "wi-fi": [0.0, 1.0, 0.0], "rede": [0.0, 0.9, 0.0],
    "cabo": [0.2, 0.5, 0.2],
    "liga": [0.0, 0.0, 1.0], "desliga": [0.0, 0.0, 1.0], "desligando": [0.0, 0.0, 1.0],
    "reiniciando": [0.0, 0.1, 0.9], "tomada": [0.0, 0.0, 0.8], "nobreak": [0.0, 0.0, 0.9],
}

BASE = {
    101: "Projetor sem imagem",
    102: "Sem internet no laboratório",
    103: "Nobreak apitando e desligando",
    104: "Datashow desligando sozinho",
    105: "Cabo de rede solto",
}


def cosseno(a, b):
    """Pronto (é o do Passo 1). Vetor só de zeros: devolve 0.0 (nada a ver com nada)."""
    norma_a = math.sqrt(sum(x * x for x in a))
    norma_b = math.sqrt(sum(y * y for y in b))
    if norma_a == 0 or norma_b == 0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (norma_a * norma_b)


def vetor_do_texto(texto):
    """A soma dos vetores das palavras conhecidas do texto (minúsculas; pontuação . , ! ?
    no fim da palavra sai). Nenhuma conhecida: [0.0, 0.0, 0.0]."""
    raise NotImplementedError


def mais_parecido(texto, base=BASE):
    """O número do chamado da base com o MAIOR cosseno com o texto (no empate, o menor
    número). Se o texto não tem nenhuma palavra conhecida, devolve None."""
    raise NotImplementedError


if __name__ == "__main__":
    for pergunta in ["O datashow não liga", "wi-fi caiu", "teclado quebrado"]:
        print(pergunta, "->", mais_parecido(pergunta))
