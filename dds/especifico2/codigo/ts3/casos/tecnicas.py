"""Três das quatro técnicas, em poucas linhas. Uso: python tecnicas.py"""
from itertools import product


def limites(minimo, maximo):
    """Os quatro valores que cercam um intervalo: o último errado e o primeiro certo de cada lado."""
    return []   # TODO: escreva aqui


def regras(condicoes):
    """Todas as colunas da tabela de decisão. Cada condição vale True ou False."""
    return []   # TODO: escreva aqui


def transicoes(permitidas, acoes):
    """Cada (situação, ação, destino). O destino é None quando a ação deve ser recusada."""
    return []   # TODO: escreva aqui


CHAMADO = {
    "ABERTO": {"assumir": "EM_ATENDIMENTO"},
    "EM_ATENDIMENTO": {"resolver": "RESOLVIDO"},
    "RESOLVIDO": {"confirmar": "FECHADO"},
    "FECHADO": {},
}


def main():
    print("Letras da sala:", limites(1, 40))
    print("Letras do problema:", limites(5, 300))
    print("\nTabela de decisão:")
    for numero, regra in enumerate(regras(["sala inteira", "impede"]), 1):
        print(f"  {numero}.", ", ".join(f"{nome}: {'sim' if vale else 'não'}" for nome, vale in regra.items()))
    print("\nSituações:")
    for situacao, acao, destino in transicoes(CHAMADO, ["assumir", "resolver", "confirmar"]):
        print(f"  {situacao:<15} {acao:<10} {destino or 'deve recusar (409)'}")


if __name__ == "__main__":
    main()
