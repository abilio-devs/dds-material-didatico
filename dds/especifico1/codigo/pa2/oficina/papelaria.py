"""Balcão de impressão da papelaria. Funciona; o dono quer a mesma coisa em Java."""


def preco_da_pagina(paginas):
    """Devolve o preço de uma página, em centavos, conforme o tamanho do pedido."""
    if paginas <= 10:
        return 50
    if paginas <= 50:
        return 40
    return 30


def total(paginas, colorido):
    """Devolve o preço do pedido, em centavos. Colorido custa o triplo."""
    valor = paginas * preco_da_pagina(paginas)
    if colorido:
        valor *= 3
    return valor


def em_reais(centavos):
    """Transforma 1250 em "R$ 12,50"."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


def main():
    """Anota pedidos até o nome vir vazio e mostra o fechamento."""
    pedidos = {}
    caixa = 0
    while True:
        nome = input("Cliente (vazio para fechar): ").strip()
        if nome == "":
            break
        texto = input("Páginas: ").strip()
        while not texto.isdecimal() or len(texto) > 4 or int(texto) == 0:
            texto = input("Só números, de 1 a 9999: ").strip()
        colorido = input("Colorido? (s/n) ").strip().lower() == "s"
        valor = total(int(texto), colorido)
        pedidos[nome] = pedidos.get(nome, 0) + valor
        caixa += valor
        print(em_reais(valor))
    for nome, valor in pedidos.items():
        print(f"{nome}: {em_reais(valor)}")
    print(f"Caixa: {em_reais(caixa)}")


main()
