"""Tira da lista o que não serve ao projeto. Uso: python filtro.py [projeto.json]"""
import json
import sys
from datetime import date
from pathlib import Path

VALE = 180   # dias: depois disso, o dado da opção precisa ser conferido de novo


def avaliar(opcao, exigencias):
    """Devolve (sai, cuidados): o que elimina a opção e o que pede atenção."""
    sai, cuidados = [], []
    for e in exigencias:
        atende = opcao["fatos"].get(e["precisa"])
        aviso = f"{e['precisa']} ({e['origem']})"
        if atende == "não":
            (sai if e["elimina"] else cuidados).append(f"não atende: {aviso}")
        elif atende == "parte":
            cuidados.append(f"só em parte: {aviso}. {opcao['notas'].get(e['precisa'], '')}")
        elif atende != "sim":
            cuidados.append(f"PESQUISE: {aviso}")
    return sai, cuidados


def main(arquivo="projeto.json", opcoes="opcoes.json", hoje=None):
    """Mostra quem fica e quem sai, em cada parte do sistema."""
    hoje = date.fromisoformat(hoje) if hoje else date.today()
    projeto = json.loads(Path(arquivo).read_text(encoding="utf-8"))
    lista = json.loads(Path(opcoes).read_text(encoding="utf-8"))
    for parte in ("tela", "servidor"):
        exigencias = [e for e in projeto["exigencias"] if e["parte"] == parte]
        print(f"== {parte}: {len(exigencias)} exigências")
        for opcao in (o for o in lista if o["parte"] == parte):
            sai, cuidados = avaliar(opcao, exigencias)
            print("SAI " if sai else "FICA", opcao["nome"])
            for motivo in sai or cuidados:
                print("     ", motivo)
            if not sai and (hoje - date.fromisoformat(opcao["conferido_em"])).days > VALE:
                print("      CONFIRA DE NOVO: dados de", opcao["conferido_em"])


if __name__ == "__main__":
    main(*sys.argv[1:4])
