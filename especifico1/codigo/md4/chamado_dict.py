"""O chamado do 2º ano: um dicionário de um lado, as funções de outro."""
from datetime import datetime, timedelta

PRAZOS = {"alta": 2, "média": 24, "baixa": 120}  # horas corridas, RN02


def vencimento(chamado):
    """Devolve a data e a hora em que o prazo acaba."""
    return chamado["aberto_em"] + timedelta(hours=PRAZOS[chamado["prioridade"]])


if __name__ == "__main__":
    chamado = {"numero": 41, "sala": "Lab 2", "prioridade": "alta",
               "situacao": "aberto", "aberto_em": datetime(2027, 3, 8, 8, 0)}
    print("vence:", vencimento(chamado))
    chamado["situacao"] = "resolvidoo"   # ninguém reclama
    print("situação:", chamado["situacao"])
