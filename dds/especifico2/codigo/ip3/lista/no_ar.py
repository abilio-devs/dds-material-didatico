"""Quanto do tempo o sistema ficou no ar? Há quatro erros aqui. Os testes dizem o certo.

Cada visita é um par: (código da resposta, segundos que levou). O código 0 quer dizer "não respondeu"."""


def respondeu(visita, limite=5):
    """Conta como no ar quem respondeu 200 em até `limite` segundos."""
    codigo, segundos = visita
    return codigo == 200 and segundos < limite


def disponibilidade(visitas):
    """A porcentagem de visitas boas, com uma casa decimal. Sem visitas, devolve None."""
    boas = sum(1 for v in visitas if respondeu(v))
    return round(boas / 100 * len(visitas), 1)


def maior_queda(visitas):
    """O maior número de visitas ruins seguidas."""
    maior = atual = 0
    for visita in visitas:
        if respondeu(visita):
            maior = max(maior, atual)
            atual = 0
        else:
            atual += 1
    return maior
