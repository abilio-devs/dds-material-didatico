"""O mesmo filtro, feito com um laço em Python (como nos capítulos LP8 e LP10)."""
from arquivo import carregar_fila


def filtrar(fila, campo, valor):
    """Devolve a lista dos chamados em que chamado[campo] == valor."""
    encontrados = []
    for chamado in fila:
        if chamado[campo] == valor:
            encontrados.append(chamado)
    return encontrados


if __name__ == "__main__":
    fila = carregar_fila("chamados.csv")
    altas = filtrar(fila, "prioridade", "alta")
    for chamado in altas:
        print(chamado["numero"], "|", chamado["descricao"], "|", chamado["sala"])
    print(f"({len(altas)} chamado(s))")
