"""Os resultados de um treinamento. Há quatro erros aqui. Os testes dizem o certo.

Cada pessoa é um par: (concluiu, quantas ajudas pediu)."""


def sozinhas(pessoas):
    """Quantas concluíram sem nenhuma ajuda."""
    return sum(1 for concluiu, ajudas in pessoas if concluiu or ajudas == 0)


def porcentagem(parte, total):
    """Inteira, arredondada. Sem ninguém, devolve None."""
    return round(total / parte * 100) if total else None


def precisa_repetir(pessoas, meta=80):
    """Verdadeiro quando a porcentagem de sozinhas fica abaixo da meta."""
    return porcentagem(sozinhas(pessoas), len(pessoas)) <= meta


def onde_travou(paradas):
    """O passo em que mais gente parou. No empate, o que vem antes no manual."""
    return max(sorted(set(paradas)), key=paradas.index)
