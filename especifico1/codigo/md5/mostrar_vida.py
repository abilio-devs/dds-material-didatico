"""Lê a vida de um objeto num JSON, mostra a tabela e grava o diagrama de estados."""
import json
import sys
from pathlib import Path


def sem_repetir(nomes):
    """Tira os repetidos e mantém a ordem."""
    return list(dict.fromkeys(nomes))


def estados(vida):
    """Todos os estados citados, a partir do inicial."""
    citados = [nome for t in vida["transicoes"] for nome in (t["de"], t["para"])]
    return sem_repetir([vida["inicio"], *citados, *vida["fim"]])


def avisos(vida):
    """Aponta o que parece esquecimento no desenho."""
    chegam = {t["para"] for t in vida["transicoes"]} | {vida["inicio"]}
    saem = {t["de"] for t in vida["transicoes"]}
    lista = []
    for nome in estados(vida):
        if nome not in saem and nome not in vida["fim"]:
            lista.append(f"ninguém sai de '{nome}'. Falta uma seta, ou é um fim?")
        if nome in saem and nome in vida["fim"]:
            lista.append(f"'{nome}' é um fim, mas tem seta saindo")
        if nome not in chegam:
            lista.append(f"ninguém chega a '{nome}'")
    vistos = set()
    for t in vida["transicoes"]:
        chave = (t["de"], t["evento"], t["condicao"])
        if chave in vistos:
            lista.append(f"'{t['evento']}' sai duas vezes de '{t['de']}' com a mesma condição")
        vistos.add(chave)
    return lista


def tabela(vida):
    """Uma linha para cada evento e uma coluna para cada estado."""
    colunas = estados(vida)
    largura = max(len(nome) for nome in [*colunas, *(t["evento"] for t in vida["transicoes"])]) + 2
    linhas = [["", *colunas]]
    for evento in sem_repetir(t["evento"] for t in vida["transicoes"]):
        destinos = {t["de"]: t["para"] for t in vida["transicoes"] if t["evento"] == evento}
        linhas.append([evento, *(destinos.get(nome, "-") for nome in colunas)])
    return "\n".join("".join(celula.ljust(largura) for celula in linha).rstrip()
                     for linha in linhas)


def mermaid(vida):
    """O diagrama de estados em Mermaid."""
    apelido = {nome: f"e{n}" for n, nome in enumerate(estados(vida), 1)}
    linhas = ["stateDiagram-v2"]
    linhas += [f'    state "{nome}" as {curto}' for nome, curto in apelido.items()]
    linhas.append(f"    [*] --> {apelido[vida['inicio']]}")
    for t in vida["transicoes"]:
        guarda = f" [{t['condicao']}]" if t["condicao"] else ""
        linhas.append(f"    {apelido[t['de']]} --> {apelido[t['para']]} : {t['evento']}{guarda}")
    linhas += [f"    {apelido[nome]} --> [*]" for nome in vida["fim"]]
    return "\n".join(linhas)


def main(arquivo="vida.json"):
    """Mostra a tabela e os avisos e grava o desenho ao lado do JSON."""
    caminho = Path(arquivo)
    vida = json.loads(caminho.read_text(encoding="utf-8"))
    print(tabela(vida), end="\n\n")
    for aviso in avisos(vida):
        print("ATENÇÃO:", aviso)
    print(f"estados: {len(estados(vida))}, transições: {len(vida['transicoes'])}")
    saida = caminho.with_suffix(".md")
    saida.write_text(f"# Diagrama de estados\n\n```mermaid\n{mermaid(vida)}\n```\n",
                     encoding="utf-8")
    print(f"{saida.name} gravado")


if __name__ == "__main__":
    main(*sys.argv[1:2])
