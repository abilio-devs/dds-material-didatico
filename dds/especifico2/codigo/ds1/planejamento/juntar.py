"""Junta o que ficou da versão 1.0 e os recados numa lista só: o plano.json."""
import json
import sys
from pathlib import Path


def trabalho(numero, titulo, origem, nota=""):
    """Um trabalho novo, com os campos que a equipe vai preencher."""
    return {"id": f"T{numero:02}", "titulo": titulo, "origem": origem, "valor": "",
            "horas": None, "depende": [], "pronto": "", "responsavel": "",
            "ciclo": None, "nota": nota}


def juntar(entrega, recados):
    """Pega os requisitos que não estão prontos, os defeitos adiados e os recados."""
    achados = [(r["titulo"], r["id"], r["falta"]) for r in entrega["requisitos"]
               if r["situacao"] != "pronto"]
    achados += [(d["descricao"], d["id"], d["gravidade"]) for d in entrega["defeitos"]
                if d["destino"] == "depois"]
    for linha in recados.splitlines():
        if linha.strip():
            codigo, texto = linha.split("|", 1)
            achados.append((texto.strip(), codigo.strip(), ""))
    return [trabalho(n, *achado) for n, achado in enumerate(achados, 1)]


def main(entrega="../entrega.json", recados="recados.txt", destino="plano.json"):
    """Cria o plano.json, sem nunca apagar um que já existe."""
    if Path(destino).exists():
        sys.exit(f"{destino} já existe. Apague ou mude o nome dele antes, se quiser recomeçar.")
    lista = juntar(json.loads(Path(entrega).read_text(encoding="utf-8")),
                   Path(recados).read_text(encoding="utf-8"))
    plano = {"equipe": {"pessoas": [], "horas_por_pessoa": None, "fator": None},
             "calendario": {"inicio": "", "prazo": "", "sem_projeto": []},
             "trabalhos": lista}
    Path(destino).write_text(json.dumps(plano, ensure_ascii=False, indent=2) + "\n",
                             encoding="utf-8")
    for t in lista:
        print(f"{t['id']} {t['titulo']} ({t['origem']})")
    print(f"{len(lista)} trabalhos em {destino}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
