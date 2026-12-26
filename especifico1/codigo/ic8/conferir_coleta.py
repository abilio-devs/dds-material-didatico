"""Compara o coleta.db com a ficha da máquina. Uso: python conferir_coleta.py PASTA"""
import json
import sqlite3
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path


def conferir(ficha, linhas, modificado):
    """linhas: (ponto, valor, unidade, situacao, medido_em)."""
    problemas = []
    for ponto in ficha["pontos"]:
        if not ponto.get("coletar", True):
            continue
        nome = ponto["nome"]
        minhas = [l for l in linhas if l[0] == nome]
        if not minhas:
            problemas.append(f"{nome}: nenhuma medida")
            continue
        if {l[2] for l in minhas} != {ponto["unidade"]}:
            problemas.append(f"{nome}: a máquina diz {ponto['unidade']}, e o banco diz {minhas[0][2]}")
        medidas = [v for v in ponto["valores"] if v is not None]
        gravadas = [l[1] for l in minhas if l[1] is not None]
        for qual, funcao in (("maior", max), ("menor", min)):
            certo = funcao(medidas)
            if not gravadas or abs(funcao(gravadas) - certo) > ponto["tolera"]:
                problemas.append(f"{nome}: o {qual} valor foi {certo}, e no banco é {funcao(gravadas) if gravadas else 'nenhum'}")
        sem = [l for l in minhas if l[3] == "sem medida"]
        if None in ponto["valores"] and (not sem or any(l[1] is not None for l in sem)):
            problemas.append(f"{nome}: o sensor falhou, e o banco não conta isso")
        if len(minhas) > ponto.get("maximo", 10_000):
            problemas.append(f"{nome}: {len(minhas)} linhas para tão pouca mudança")
        ultima = datetime.fromisoformat(max(l[4] for l in minhas))
        if ultima.tzinfo is None:
            problemas.append(f"{nome}: a hora não diz o fuso")
        elif (modificado - ultima) < timedelta(seconds=ficha.get("atraso_s", 0)) * 0.9:
            problemas.append(f"{nome}: a hora gravada é a da chegada, e não a da medida")
    return problemas


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_coleta.py PASTA")
    pasta = Path(sys.argv[1])
    caminho = pasta / "coleta.db"
    if not caminho.exists():
        sys.exit("Falta o coleta.db: rode o coletor antes")
    banco = sqlite3.connect(caminho)
    linhas = banco.execute("SELECT ponto, valor, unidade, situacao, medido_em FROM coleta").fetchall()
    banco.close()
    ficha = json.loads((pasta / "maquina.json").read_text(encoding="utf-8"))
    achados = conferir(ficha, linhas, datetime.fromtimestamp(caminho.stat().st_mtime, UTC))
    print("\n".join(achados) if achados else "OK: pegou os picos, contou as falhas e não encheu o banco à toa")
    sys.exit(1 if achados else 0)
