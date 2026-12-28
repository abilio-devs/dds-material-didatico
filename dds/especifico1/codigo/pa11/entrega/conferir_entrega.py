"""Confere se a versão está pronta para sair.

Uso, na raiz do projeto: python conferir_entrega.py
"""

import json
import re
import subprocess
import sys
from pathlib import Path

SITUACOES = ("pronto", "parcial", "fora")
RESULTADOS = ("passou", "falhou")
GRAVIDADES = ("impede", "atrapalha", "detalhe")
DESTINOS = ("corrigido", "depois")
DOCUMENTOS = {
    "README.md": ["ligar", "licença", "equipe"],
    "MANUAL.md": ["abrir", "assumir"],
    "API.md": ["/api/chamados"],
    "LICENSE": [],
}


def existe_teste(raiz, prova):
    """Diz se a prova, no formato Classe.metodo, existe na pasta teste."""
    classe, _, metodo = prova.partition(".")
    arquivo = raiz / "teste" / f"{classe}.java"
    return arquivo.exists() and f"void {metodo}(" in arquivo.read_text(encoding="utf-8")


def conferir_requisitos(raiz, entrega):
    passos = {passo["id"] for passo in entrega["roteiro"]}
    for requisito in entrega["requisitos"]:
        nome, situacao = requisito["id"], requisito["situacao"]
        if situacao not in SITUACOES:
            yield f"{nome}: diga se está pronto, parcial ou fora"
            continue
        if situacao != "fora" and not requisito["prova"]:
            yield f"{nome}: está {situacao}, e não há prova"
        if situacao != "pronto" and len(requisito["falta"].split()) < 3:
            yield f"{nome}: está {situacao}, e não diz o que falta"
        for prova in requisito["prova"]:
            if prova not in passos and not existe_teste(raiz, prova):
                yield f"{nome}: não achei a prova {prova}"


def conferir_roteiro(entrega):
    achados = {defeito.get("passo") for defeito in entrega["defeitos"]}
    for passo in entrega["roteiro"]:
        if passo["resultado"] not in RESULTADOS:
            yield f"{passo['id']}: ninguém testou ainda"
        elif passo["resultado"] == "falhou" and passo["id"] not in achados:
            yield f"{passo['id']}: falhou, e nenhum defeito foi anotado"


def conferir_defeitos(entrega):
    for defeito in entrega["defeitos"]:
        nome = defeito["id"]
        if defeito.get("gravidade") not in GRAVIDADES:
            yield f"{nome}: a gravidade é impede, atrapalha ou detalhe"
        if defeito.get("destino") not in DESTINOS:
            yield f"{nome}: o destino é corrigido ou depois"
        elif defeito.get("gravidade") == "impede" and defeito["destino"] == "depois":
            yield f"{nome}: impede o uso, e a versão não sai com ele"


def conferir_documentos(raiz):
    for nome, palavras in DOCUMENTOS.items():
        arquivo = raiz / nome
        if not arquivo.exists():
            yield f"falta o {nome}"
            continue
        texto = arquivo.read_text(encoding="utf-8").lower()
        for palavra in palavras:
            if palavra not in texto:
                yield f"{nome}: não fala de “{palavra}”"


def arquivos_do_git(raiz):
    saida = subprocess.run(["git", "ls-files", "-z"], cwd=raiz, capture_output=True, check=False)
    if saida.returncode != 0:
        return None
    return [raiz / nome for nome in saida.stdout.decode("utf-8").split("\0") if nome]


def conferir_segredos(raiz):
    arquivos = arquivos_do_git(raiz)
    if arquivos is None:
        yield "esta pasta não está no Git"
        return
    for arquivo in arquivos:
        if arquivo.name == "banco.properties":
            yield "o banco.properties está no Git: troque a senha no Neon hoje"
        elif arquivo.suffix in {".md", ".properties", ".java", ".js", ".yml", ".json"} and arquivo.exists():
            texto = arquivo.read_text(encoding="utf-8", errors="replace")
            if re.search(r"\bnpg_\w{8,}|\bep-(?!exemplo)[a-z]+-[a-z0-9-]+\.", texto):
                yield f"{arquivo.name}: parece ter o endereço ou a senha do banco"


def conferir(raiz):
    entrega = json.loads((raiz / "entrega.json").read_text(encoding="utf-8"))
    if not re.fullmatch(r"\d+\.\d+\.\d+", entrega["versao"]):
        yield "a versão tem três números, como 1.0.0"
    yield from conferir_requisitos(raiz, entrega)
    yield from conferir_roteiro(entrega)
    yield from conferir_defeitos(entrega)
    yield from conferir_documentos(raiz)
    yield from conferir_segredos(raiz)


def principal():
    problemas = list(conferir(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
    for problema in problemas:
        print("FALTA:", problema)
    print("OK: pode sair" if not problemas else f"{len(problemas)} a resolver")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(principal())
