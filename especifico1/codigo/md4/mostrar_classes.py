"""Lê um arquivo Python e grava o classes.md com o diagrama de classes em Mermaid."""
import ast
import sys
from pathlib import Path


def atributos(classe):
    """Os nomes que aparecem como self.nome = ... no __init__."""
    nomes = []
    for metodo in classe.body:
        if isinstance(metodo, ast.FunctionDef) and metodo.name == "__init__":
            for no in ast.walk(metodo):
                if (isinstance(no, ast.Attribute) and isinstance(no.ctx, ast.Store)
                        and no.attr not in nomes):
                    nomes.append(no.attr)
    return nomes


def metodos(classe):
    """Os métodos, com os parâmetros. O __init__ e as propriedades ficam de fora."""
    linhas = []
    for no in classe.body:
        if (isinstance(no, ast.FunctionDef) and not no.name.startswith("__")
                and not no.decorator_list):
            parametros = ", ".join(arg.arg for arg in no.args.args[1:])
            linhas.append(f"{no.name}({parametros})")
    return linhas


def sinal(nome):
    """Na UML, + é público e - é privado."""
    return "-" if nome.startswith("_") else "+"


def ler_classes(codigo):
    """Devolve (nome, atributos, métodos) de cada classe do código."""
    return [(no.name, atributos(no), metodos(no))
            for no in ast.parse(codigo).body if isinstance(no, ast.ClassDef)]


def mermaid(classes, ligacoes):
    """Monta o texto do diagrama."""
    linhas = ["classDiagram"]
    for nome, dados, acoes in classes:
        linhas.append(f"    class {nome} {{")
        linhas += [f"        {sinal(item)}{item.lstrip('_')}" for item in dados + acoes]
        linhas.append("    }")
    return "\n".join(linhas + [f"    {ligacao}" for ligacao in ligacoes])


def main(arquivo="helpdesk.py", arquivo_ligacoes="ligacoes.txt"):
    """Grava o classes.md e mostra a contagem."""
    classes = ler_classes(Path(arquivo).read_text(encoding="utf-8"))
    caminho = Path(arquivo_ligacoes)
    texto = caminho.read_text(encoding="utf-8") if caminho.exists() else ""
    ligacoes = [linha.strip() for linha in texto.splitlines() if linha.strip()]
    diagrama = mermaid(classes, ligacoes)
    Path("classes.md").write_text(f"# Diagrama de classes\n\n```mermaid\n{diagrama}\n```\n",
                                  encoding="utf-8")
    for nome, dados, acoes in classes:
        print(f"{nome}: {len(dados)} atributos, {len(acoes)} métodos")
    print(f"classes.md gravado: {len(classes)} classes, {len(ligacoes)} ligações")


if __name__ == "__main__":
    main(*sys.argv[1:3])
