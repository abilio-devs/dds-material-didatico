"""Confere se o projeto está pronto para ganhar um nome. Uso, na raiz: python versao/conferir_versao.py 2.0.0"""
import json
import re
import subprocess
import sys
from pathlib import Path

SECOES = ("O que é", "Como usar", "Como rodar", "Como testar", "Decisões", "Equipe", "Licença")
SEGREDOS = (".env", "id_rsa", ".pem", ".key")


def versoes(raiz):
    """A versão escrita em cada lugar do projeto."""
    pom = (raiz / "api/pom.xml").read_text(encoding="utf-8")
    sem_pai = re.sub(r"<parent>.*?</parent>", "", pom, flags=re.S)
    mudancas = (raiz / "CHANGELOG.md").read_text(encoding="utf-8")
    titulo = re.search(r"^## \[?(\d+\.\d+\.\d+)", mudancas, flags=re.M)
    return {
        "api/pom.xml": re.search(r"<version>(.*?)</version>", sem_pai).group(1),
        "tela/package.json": json.loads((raiz / "tela/package.json").read_text(encoding="utf-8"))["version"],
        "CHANGELOG.md": titulo.group(1) if titulo else "nenhuma",
    }


def versoes_diferentes(raiz, esperada):
    """Uma frase para cada lugar que não diz a versão esperada."""
    return []   # TODO: escreva aqui


def secoes_que_faltam(leiame):
    """Uma frase para cada seção que falta ou está vazia no README."""
    return []   # TODO: escreva aqui


def caminhos_quebrados(raiz, leiame):
    """Uma frase para cada link do README que aponta para um arquivo que não existe."""
    return []   # TODO: escreva aqui


def segredos_no_git(arquivos):
    """Uma frase para cada arquivo do Git com cara de segredo. O .env.exemplo pode."""
    return []   # TODO: escreva aqui


def main(esperada):
    raiz = Path.cwd()
    leiame = (raiz / "README.md").read_text(encoding="utf-8")
    arquivos = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
    problemas = (versoes_diferentes(raiz, esperada) + secoes_que_faltam(leiame)
                 + caminhos_quebrados(raiz, leiame) + segredos_no_git(arquivos))
    print("\n".join(problemas) or f"OK: pronto para virar v{esperada}")
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Diga a versão: python versao/conferir_versao.py 2.0.0")
    main(sys.argv[1])
