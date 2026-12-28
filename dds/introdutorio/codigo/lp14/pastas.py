"""Ferramentas de disco para o help desk."""
from pathlib import Path


def tamanho_pasta(caminho):
    """Devolve o tamanho total, em bytes, de uma pasta e das subpastas.

    Recursiva: para cada subpasta, chama a si mesma.
    Caso base: um arquivo, que devolve o próprio tamanho.
    """
    caminho = Path(caminho)
    if caminho.is_file():
        return caminho.stat().st_size
    total = 0
    for item in caminho.iterdir():
        total = total + tamanho_pasta(item)
    return total


def formatar_bytes(n):
    """Devolve um texto como "1.5 MB" a partir de um número de bytes."""
    for unidade in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.1f} {unidade}"
        n = n / 1024
    return f"{n:.1f} TB"


if __name__ == "__main__":
    pasta = input("Pasta: ").strip()
    print(formatar_bytes(tamanho_pasta(pasta)))
