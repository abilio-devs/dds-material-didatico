"""Mostra que linguagens este computador já roda. Só o Python é necessário para usar."""
import shutil
import subprocess

COMANDOS = [
    ("Python", ["python", "--version"]),
    ("Git", ["git", "--version"]),
    ("Java", ["java", "--version"]),
    ("Compilador Java", ["javac", "--version"]),
    ("Node", ["node", "--version"]),
    ("PHP", ["php", "--version"]),
    ("Rust", ["rustc", "--version"]),
    ("Go", ["go", "version"]),
]


def versao(comando):
    """A primeira linha da resposta, ou None se o comando não existe ou falha."""
    caminho = shutil.which(comando[0])
    if caminho is None:
        return None
    resposta = subprocess.run([caminho, *comando[1:]], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", check=False)
    linhas = resposta.stdout.strip().splitlines()
    return linhas[0] if resposta.returncode == 0 and linhas else None


if __name__ == "__main__":
    for nome, comando in COMANDOS:
        print(f"{nome:16}{versao(comando) or 'não encontrado'}")
