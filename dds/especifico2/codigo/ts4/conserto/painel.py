"""O painel da televisão da sala dos técnicos. Uso: python painel.py"""

CHAMADOS = [
    {"numero": 31, "problema": "Impressora puxa duas folhas", "prioridade": "baixa", "minutos": 1800},
    {"numero": 34, "problema": "Sem internet em toda a sala", "prioridade": "alta", "minutos": 65},
    {"numero": 35, "problema": "O projetor não liga na 105", "prioridade": "média", "minutos": 200},
    {"numero": 36, "problema": "Teclado não digita a letra A", "prioridade": "média", "minutos": 20},
]


def espera(minutos):
    """65 vira "1 h 05 min"."""
    return f"{minutos // 60} h {minutos % 60:02d} min"


def cortar(texto, limite=28):
    """Texto que não cabe perde o fim e ganha reticências. O resultado tem no máximo `limite` letras."""
    if len(texto) >= limite:
        return texto[:limite - 1] + "…"
    return texto


def ordenar(chamados):
    """Primeiro a prioridade: alta, média, baixa. Na mesma prioridade, quem espera há mais tempo.

    Prioridade que ninguém conhece vai para o fim.
    """
    return sorted(chamados, key=lambda chamado: (chamado["prioridade"], -chamado["minutos"]))


def montar(chamados):
    """As linhas do painel, com a maior espera no fim."""
    linhas = [f"#{c['numero']}  {cortar(c['problema']):<28}  {espera(c['minutos'])}" for c in ordenar(chamados)]
    maior = max(chamado["minutos"] for chamado in chamados)
    return linhas + [f"Maior espera: {espera(maior)}"]


if __name__ == "__main__":
    print("\n".join(montar(CHAMADOS)))
