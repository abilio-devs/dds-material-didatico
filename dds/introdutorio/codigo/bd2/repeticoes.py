"""Procura, na planilha de chamados, os dados que se repetem.

Rode: python repeticoes.py solicitante
(troque solicitante por qualquer coluna: tecnico, categoria, patrimonio...)
"""
import csv
import sys

SEPARADOR = ";"  # quem digitou dois valores numa célula usou ;


def carregar(caminho="chamados_planilha.csv"):
    """Lê a planilha e devolve uma lista de dicionários (como no LP10)."""
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def agrupar(linhas, coluna):
    """Devolve um dicionário: valor da coluna -> lista das linhas com ele.
    Linhas com a coluna vazia ficam de fora."""
    grupos = {}
    for linha in linhas:
        valor = linha[coluna]
        if valor:
            grupos.setdefault(valor, []).append(linha)
    return grupos


def andam_juntas(linhas, coluna):
    """Colunas que nunca mudam enquanto o valor da coluna é o mesmo.
    Só conta valores que aparecem em duas linhas ou mais."""
    grupos = agrupar(linhas, coluna)
    repetidos = [g for g in grupos.values() if len(g) >= 2]
    if not repetidos:
        return []
    juntas = []
    for outra in linhas[0]:
        if outra == coluna:
            continue
        if all(len({linha[outra] for linha in g}) == 1 for g in repetidos):
            juntas.append(outra)
    return juntas


def celulas_com_varios(linhas):
    """Devolve (numero, coluna, valor) das células com mais de um valor."""
    achados = []
    for linha in linhas:
        for coluna, valor in linha.items():
            if SEPARADOR in valor:
                achados.append((linha["numero"], coluna, valor))
    return achados


if __name__ == "__main__":
    coluna = sys.argv[1] if len(sys.argv) > 1 else "solicitante"
    linhas = carregar()
    grupos = agrupar(linhas, coluna)
    print(f"{len(linhas)} linhas, {len(grupos)} valores diferentes em {coluna}")
    for valor, grupo in sorted(grupos.items(), key=lambda par: -len(par[1])):
        print(f"  {valor}: {len(grupo)} linha(s)")
    juntas = andam_juntas(linhas, coluna)
    print("Sempre iguais quando", coluna, "se repete:", ", ".join(juntas) or "nenhuma")
    for numero, col, valor in celulas_com_varios(linhas):
        print(f"Célula com mais de um valor: chamado {numero}, {col} = {valor}")
