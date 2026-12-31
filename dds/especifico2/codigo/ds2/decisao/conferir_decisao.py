"""Confere se o registro de decisão está completo. Uso: python conferir_decisao.py arquivo.md"""
import re
import sys
from pathlib import Path

PARTES = ["Contexto", "Decisão", "Alternativas", "Consequências", "Rever quando"]
ENFEITES = ["melhor", "moderna", "moderno", "mais usada", "mais usado", "robusta", "robusto"]


def separar(texto):
    """Devolve {título da parte: conteúdo}."""
    pedacos = re.split(r"^## (.+)$", texto, flags=re.MULTILINE)
    return {titulo.strip(): corpo.strip() for titulo, corpo in zip(pedacos[1::2], pedacos[2::2])}


def problemas(texto):
    """O que falta no registro."""
    partes = separar(texto)
    achados = [f"FALTA: a parte {nome}" for nome in PARTES if not partes.get(nome)]
    itens = [linha for linha in partes.get("Alternativas", "").splitlines()
             if linha.startswith("- ")]
    if len(itens) < 2:
        achados.append("FALTA: duas alternativas, uma por linha, começando com '- '")
    consequencias = partes.get("Consequências", "").lower()
    for lado in ("ganhamos", "perdemos"):
        if lado not in consequencias:
            achados.append(f"FALTA: o que {lado}, nas Consequências")
    for palavra in ENFEITES:
        if re.search(rf"\b{palavra}\b", texto.lower()):
            achados.append(f"ENFEITE: '{palavra}' não é motivo. Diga em quê, e com que prova")
    return achados


def main(arquivo):
    """Mostra os problemas ou OK."""
    achados = problemas(Path(arquivo).read_text(encoding="utf-8"))
    print("\n".join(achados) or "OK: o registro está completo. Está convincente?")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_decisao.py arquivo.md")
    main(sys.argv[1])
