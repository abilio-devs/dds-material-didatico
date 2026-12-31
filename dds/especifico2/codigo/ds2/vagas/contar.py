"""Conta em quantas vagas cada ferramenta aparece. Uso: python contar.py [vagas.txt]"""
import sys
from pathlib import Path

PROCURAR = ["SQL", "Git", "JavaScript", "TypeScript", "React", "Java", "Spring Boot",
            "PHP", "Node", "Rust", "inglês"]


def ler(texto):
    """Devolve as linhas de ferramentas, sem os comentários e as linhas vazias."""
    linhas = [linha.strip() for linha in texto.splitlines()]
    return [linha.split("|", 1)[1] for linha in linhas if linha and not linha.startswith("#")]


def contar(vagas, ferramenta):
    """Em quantas vagas a ferramenta aparece."""
    return sum(ferramenta.lower() in vaga.lower() for vaga in vagas)


def main(arquivo="vagas.txt"):
    """Mostra a contagem, da mais pedida para a menos pedida."""
    vagas = ler(Path(arquivo).read_text(encoding="utf-8"))
    contagem = {f: contar(vagas, f) for f in PROCURAR}
    for ferramenta, vezes in sorted(contagem.items(), key=lambda par: -par[1]):
        print(f"{ferramenta:<12} {vezes:>2} de {len(vagas)}")


if __name__ == "__main__":
    main(*sys.argv[1:2])
