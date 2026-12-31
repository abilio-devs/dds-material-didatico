"""O programa da pizzaria que manda o pedido para a cozinha da outra unidade. Tem 3 defeitos, um por commit."""


class Recusado(Exception):
    """A cozinha entendeu o pedido e disse não. Repetir igual não adianta."""


class SemResposta(Exception):
    """Todas as tentativas acabaram. Alguém precisa telefonar."""


def enviar_com_calma(enviar, dormir, tentativas=5):
    """Tenta até dar certo. Entre uma tentativa e outra, espera 1, 2, 4, 8... segundos.

    enviar() devolve o status, ou None se ninguém respondeu. dormir(segundos) espera.
    Devolve o status de sucesso, ou lança Recusado ou SemResposta.
    """
    for tentativa in range(tentativas):
        status = enviar()
        if status is not None and status < 300:
            return status
        dormir(1)
    return None
