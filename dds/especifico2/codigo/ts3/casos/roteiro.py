"""Confere os casos e escreve o roteiro para outra pessoa executar. Uso: python roteiro.py [casos.csv]"""
import csv
import sys
from collections import Counter
from pathlib import Path

CAMPOS = ("id", "requisito", "tecnica", "preparacao", "passos", "dados", "esperado")
TECNICAS = ("grupo", "limite", "decisão", "estado")
VAGAS = ("funciona", "corretamente", "normalmente", "como esperado", "dá certo", "dá erro")


def vazios(casos):
    """Uma frase para cada campo vazio, como "C02: falta preparacao"."""
    return []   # TODO: escreva aqui


def vagos(casos):
    """Os `id` dos casos cujo resultado esperado usa uma das palavras VAGAS, sem ligar para maiúsculas."""
    return []   # TODO: escreva aqui


def problemas(casos):
    lista = vazios(casos) + [f"{codigo}: o esperado não diz o que ver na tela" for codigo in vagos(casos)]
    lista += [f"{codigo}: repetido" for codigo, vezes in Counter(c["id"] for c in casos).items() if vezes > 1]
    lista += [f"{c['id']}: técnica desconhecida: {c['tecnica']}" for c in casos if c["tecnica"] not in TECNICAS]
    return lista


def escrever(casos):
    """O roteiro em Markdown, com lugar para o resultado."""
    partes = ["# Roteiro de teste\n\nQuem executa: ____________  Versão: ________  Data: ________\n\n"
              "Prepare o ambiente antes do primeiro caso. Se um passo não der para fazer, marque **bloqueado** e siga.\n"]
    for caso in casos:
        partes.append(f"\n## {caso['id']}: {caso['requisito']}\n\n**Antes:** {caso['preparacao']}\n\n"
                      f"**Faça:** {caso['passos']}\n\n**Com:** {caso['dados']}\n\n**Deve aparecer:** {caso['esperado']}\n\n"
                      "[ ] passou  [ ] falhou  [ ] bloqueado  **O que apareceu:** ____________________\n")
    return "".join(partes)


def main():
    arquivo = Path(sys.argv[1] if len(sys.argv) > 1 else "casos.csv")
    with arquivo.open(encoding="utf-8-sig", newline="") as aberto:
        casos = list(csv.DictReader(aberto, delimiter=";"))
    print("Casos por requisito:", dict(Counter(c["requisito"] for c in casos)))
    print("Casos por técnica:", dict(Counter(c["tecnica"] for c in casos)))
    achados = problemas(casos)
    if achados:
        print("\n".join("ARRUME  " + frase for frase in achados))
        return 1
    Path("ROTEIRO.md").write_text(escrever(casos), encoding="utf-8")
    print(f"OK: ROTEIRO.md com {len(casos)} casos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
