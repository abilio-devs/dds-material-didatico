"""Transforma mensagens de commit em notas da versão. Tem 3 defeitos."""

TITULOS = {"acrescenta": "Novo", "muda": "Mudou", "corrige": "Corrigido"}


def notas(mensagens):
    """Agrupa por tipo, na ordem de TITULOS. O que não é para o público, como "interno:", fica de fora."""
    grupos = {titulo: [] for titulo in TITULOS.values()}
    for mensagem in mensagens:
        tipo, texto = mensagem.split(":")
        titulo = TITULOS.get(tipo, "Novo")
        grupos[titulo].append(texto)
    linhas = []
    for titulo, textos in grupos.items():
        linhas.append(f"### {titulo}")
        linhas += [f"- {texto}" for texto in textos]
    return "\n".join(linhas)
