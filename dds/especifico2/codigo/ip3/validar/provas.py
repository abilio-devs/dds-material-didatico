"""As contas da validação. Nenhuma função daqui usa a internet: por isso dá para testar cada uma."""
from datetime import datetime, timedelta, timezone

# O horário de Brasília está três horas atrás da hora universal.
BRASILIA = timezone(timedelta(hours=-3))
PRAZO_EM_HORAS = {"alta": 2, "média": 24, "baixa": 120}


def linha(item, esperado, obtido, quando):
    """Uma linha da lista de validação. A situação é "passou" ou "falhou", e nasce da comparação."""
    raise NotImplementedError("escreva no Passo 3")


def hora_certa(aberto_em, agora, tolerancia=2):
    """A hora do chamado está a no máximo `tolerancia` minutos da hora de verdade, para mais ou para menos?

    `aberto_em` vem como texto, "2027-04-15T09:30:05". `agora` é um datetime, também sem fuso.
    """
    raise NotImplementedError("escreva no Passo 3")


def prazo_certo(chamado):
    """O `venceEm` é o `abertoEm` mais o prazo da prioridade? Prioridade desconhecida não está certa."""
    raise NotImplementedError("escreva no Passo 3")


def resumo(linhas):
    """Devolve (quantas passaram, quantas são, os itens que falharam). Lista vazia levanta ValueError."""
    raise NotImplementedError("escreva no Passo 3")
