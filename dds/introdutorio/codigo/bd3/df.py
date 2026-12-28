"""Testa uma dependência funcional nos dados de uma planilha CSV.

Rode: python df.py prioridade prazo
      python df.py solicitante email setor
      python df.py numero+patrimonio descricao --arquivo chamados_1fn.csv
A primeira coluna (ou colunas ligadas por +) é o lado que "determina".
Os dados só conseguem DERRUBAR uma dependência; quem confirma é a regra do negócio.
"""
import csv
import sys


def carregar(caminho="chamados_planilha.csv"):
    """Lê a planilha e devolve uma lista de dicionários (como no LP10)."""
    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def testar(linhas, de, para):
    """Devolve (vale, grupos, contraexemplo).

    de e para são listas de colunas. Para cada valor de 'de', guarda o primeiro
    valor de 'para' que apareceu; se aparecer outro, achou o contraexemplo."""
    visto = {}
    for linha in linhas:
        chave = tuple(linha[c] for c in de)
        if "" in chave:  # célula vazia não determina nada: pula a linha
            continue
        valor = tuple(linha[c] for c in para)
        if chave in visto and visto[chave] != valor:
            return False, len(visto), (chave, visto[chave], valor)
        visto.setdefault(chave, valor)
    return True, len(visto), None


def descrever(linhas, de, para):
    """O texto que o programa mostra na tela."""
    seta = f"{' + '.join(de)} → {', '.join(para)}"
    vale, grupos, contra = testar(linhas, de, para)
    if not vale:
        chave, um, outro = contra
        return (f"{seta}: NÃO vale. {' + '.join(chave)} aparece com "
                f"{' / '.join(um)} e com {' / '.join(outro)}")
    usadas = sum(1 for linha in linhas if "" not in [linha[c] for c in de])
    texto = f"{seta}: vale nas {usadas} linhas ({grupos} valores de {' + '.join(de)})"
    if grupos == usadas:
        texto += f"\n  Atenção: {' + '.join(de)} nunca se repete aqui. Toda coluna depende dele:" \
                 " é candidato a chave"
    return texto


if __name__ == "__main__":
    argumentos = sys.argv[1:]
    caminho = "chamados_planilha.csv"
    if "--arquivo" in argumentos:
        posicao = argumentos.index("--arquivo")
        caminho = argumentos[posicao + 1]
        del argumentos[posicao:posicao + 2]
    de = argumentos[0].split("+")
    para = argumentos[1:]
    print(descrever(carregar(caminho), de, para))
