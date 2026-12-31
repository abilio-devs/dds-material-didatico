"""Mostra onde a equipe já olhou e o que falta nos achados. Uso: python mapa.py"""
import csv
from pathlib import Path

AREAS = ("fila", "busca", "novo", "chamado")
TIPOS = ("funcional", "usabilidade", "acessibilidade", "segurança", "desempenho", "celular")
OBRIGATORIOS = ("passos", "esperado", "aconteceu", "fonte")


def ler(arquivo):
    """As linhas de um CSV com ponto e vírgula, como dicionários."""
    with Path(arquivo).open(encoding="utf-8-sig", newline="") as aberto:
        return list(csv.DictReader(aberto, delimiter=";"))


def incompletos(achados):
    """Uma frase para cada campo obrigatório vazio, como "A3: falta esperado"."""
    return []   # TODO: escreva aqui


def minutos_por_lugar(sessoes):
    """Soma os minutos de cada par (area, tipo)."""
    soma = {}
    for sessao in sessoes:
        lugar = (sessao["area"], sessao["tipo"])
        soma[lugar] = soma.get(lugar, 0) + int(sessao["minutos"])
    return soma


def sem_olhar(sessoes):
    """Os pares (area, tipo) em que ninguém passou nem um minuto, na ordem de AREAS e TIPOS."""
    return []   # TODO: escreva aqui


def main():
    achados, sessoes = ler("achados.csv"), ler("sessoes.csv")
    minutos = minutos_por_lugar(sessoes)
    print(" " * 9 + "".join(f"{tipo:>16}" for tipo in TIPOS))
    for area in AREAS:
        celulas = []
        for tipo in TIPOS:
            quantos = sum(1 for a in achados if (a["area"], a["tipo"]) == (area, tipo))
            olhou = minutos.get((area, tipo), 0)
            celulas.append(f"{f'{olhou} min, {quantos}' if olhou or quantos else '.':>16}")
        print(f"{area:<9}" + "".join(celulas))
    vazios = sem_olhar(sessoes)
    print(f"\n{len(achados)} achados. Ninguém olhou {len(vazios)} de {len(AREAS) * len(TIPOS)} lugares.")
    print("\n".join(incompletos(achados)) or "Todos os achados estão completos.")


if __name__ == "__main__":
    main()
