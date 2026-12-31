"""Transforma "dia 3 do plano" em data de verdade. Este arquivo já está pronto."""
from datetime import date, timedelta


def dias_de_trabalho(inicio, quantos, sem_aula=()):
    """As datas dos `quantos` primeiros dias de trabalho, a partir de `inicio`.

    Pula sábado, domingo e as datas de `sem_aula`. As datas vêm como "2027-04-12".
    """
    parados = {date.fromisoformat(d) for d in sem_aula}
    dia, datas = date.fromisoformat(inicio), []
    while len(datas) < quantos:
        if dia.weekday() < 5 and dia not in parados:
            datas.append(dia)
        dia += timedelta(days=1)
    return datas
