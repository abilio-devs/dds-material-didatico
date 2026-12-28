"""Soma as notas da decisao.json e mostra se a escolha aguenta uma mudança de peso."""
import json
import sys
from pathlib import Path


def avisos(decisao):
    """O que ainda é palpite na decisão."""
    faltam = []
    for criterio in decisao["criterios"]:
        nome, notas = criterio["nome"], criterio["notas"]
        if not criterio.get("prova"):
            faltam.append(f"'{nome}' não tem prova: de onde saíram as notas?")
        if len(set(notas.values())) == 1:
            faltam.append(f"'{nome}' tem a mesma nota para todas: não ajuda a decidir")
    return faltam


def pontos(criterios, opcoes):
    """Peso vezes nota, somados, para cada opção. Da maior para a menor."""
    totais = {opcao: sum(c["peso"] * c["notas"][opcao] for c in criterios) for opcao in opcoes}
    return sorted(totais.items(), key=lambda par: -par[1])


def primeira(criterios, opcoes):
    """Quem está na frente. No empate, os nomes juntos."""
    totais = pontos(criterios, opcoes)
    return " e ".join(nome for nome, total in totais if total == totais[0][1])


def viradas(decisao):
    """Que pesos, de 0 a 5, tiram a primeira colocada do lugar."""
    criterios, opcoes = decisao["criterios"], decisao["opcoes"]
    atual, mudancas = primeira(criterios, opcoes), []
    for i, criterio in enumerate(criterios):
        for peso in range(6):
            teste = [*criterios[:i], {**criterio, "peso": peso}, *criterios[i + 1:]]
            nova = primeira(teste, opcoes)
            if nova != atual:
                mudancas.append(f"'{criterio['nome']}' com peso {peso}: {nova}")
    return mudancas


def main(arquivo="decisao.json"):
    """Mostra avisos, pontos e viradas."""
    decisao = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    for aviso in avisos(decisao):
        print("FALTA:", aviso)
    for opcao, total in pontos(decisao["criterios"], decisao["opcoes"]):
        print(f"{opcao:8}{total:4}")
    for virada in viradas(decisao) or ["nenhum peso de 0 a 5 muda a escolha"]:
        print("mudaria:", virada)


if __name__ == "__main__":
    main(*sys.argv[1:2])
