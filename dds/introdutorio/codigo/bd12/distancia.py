"""Textos parecidos, vetores próximos: o cosseno em Python puro (capítulo BD12, Passo 1).

Rode: python distancia.py

Cada texto vira uma lista de 3 números, feita À MÃO, uma "nota" para cada assunto:
    [fala de projetor, fala de desligar/reiniciar, fala de internet]
Um modelo de embeddings faz a mesma coisa, sozinho, com centenas de números.
"""
import math

ASSUNTOS = ("projetor", "desliga", "internet")
TEXTOS = {
    "A": ("Projetor do Lab 3 desligando", [1.0, 1.0, 0.0]),
    "B": ("Datashow reiniciando no meio da aula", [0.9, 0.8, 0.0]),
    "C": ("Sem internet na sala 105", [0.0, 0.0, 1.0]),
    "D": ("Projetor sem imagem", [1.0, 0.0, 0.0]),
}


def produto_escalar(a, b):
    """Multiplica posição por posição e soma: [1, 2] · [3, 4] = 1*3 + 2*4 = 11."""
    return sum(x * y for x, y in zip(a, b))


def norma(v):
    """O tamanho da seta (Pitágoras): a raiz da soma dos quadrados. |[3, 4]| = 5."""
    return math.sqrt(produto_escalar(v, v))


def cosseno(a, b):
    """A semelhança: 1 = mesma direção, 0 = nada a ver (90 graus), -1 = opostos."""
    return produto_escalar(a, b) / (norma(a) * norma(b))


def distancia_cosseno(a, b):
    """O que o pgvector calcula com <=>: 1 - cosseno. 0 = iguais; quanto maior, mais longe."""
    return 1 - cosseno(a, b)


if __name__ == "__main__":
    texto_a, vetor_a = TEXTOS["A"]
    print(f"Comparando com A: {texto_a!r} {vetor_a}")
    print(f"{'texto':<40} {'vetor':<17} {'cosseno':>7} {'distância':>9} {'ângulo':>6}")
    for nome, (texto, vetor) in TEXTOS.items():
        semelhanca = cosseno(vetor_a, vetor)
        angulo = math.degrees(math.acos(min(1.0, semelhanca)))
        print(f"{nome} {texto:<38} {vetor!s:<17} {semelhanca:>7.3f} "
              f"{distancia_cosseno(vetor_a, vetor):>9.3f} {angulo:>5.0f}°")
