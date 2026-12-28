"""Resume o teste com pessoas: quem terminou cada tarefa dentro do tempo."""
import csv
import sys

LIMITES = {"abrir chamado": 60, "recusar solução": 60, "achar o prazo": 30}  # segundos
PRECISAM = 0.8   # RNF02: 4 de cada 5 pessoas


def ler(caminho):
    """Lê o CSV do teste."""
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))


def conseguiu(linha):
    """Terminou sozinha e dentro do limite."""
    return (linha["terminou"] == "sim" and linha["ajuda"] == "não"
            and int(linha["segundos"]) <= LIMITES[linha["tarefa"]])


def resumo(linhas):
    """Para cada tarefa: quantas pessoas conseguiram e quantas tentaram."""
    contas = {}
    for linha in linhas:
        certas, total = contas.get(linha["tarefa"], (0, 0))
        contas[linha["tarefa"]] = (certas + conseguiu(linha), total + 1)
    return contas


def main(caminho="teste_exemplo.csv"):
    """Mostra uma linha por tarefa, com a decisão."""
    for tarefa, (certas, total) in resumo(ler(caminho)).items():
        decisao = "cumprido" if certas >= PRECISAM * total else "NÃO cumprido"
        print(f"{tarefa}: {certas} de {total} em até {LIMITES[tarefa]} s, {decisao}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
