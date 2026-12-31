"""Acha o primeiro commit ruim cortando a lista ao meio, como o git bisect. Tem 4 erros."""


def primeiro_ruim(commits, esta_ruim):
    """commits vem do mais antigo ao mais novo. O primeiro é bom, e o último é ruim.
    Devolve (o primeiro ruim, quantos testes foram feitos)."""
    if esta_ruim(commits[0]):
        raise ValueError("o mais novo precisa ser ruim")
    bom, ruim, testes = 0, len(commits), 0
    while ruim - bom > 1:
        meio = (bom + ruim) // 2
        testes += 1
        if esta_ruim(commits[meio]):
            bom = meio
        else:
            ruim = meio
    return commits[bom], testes
