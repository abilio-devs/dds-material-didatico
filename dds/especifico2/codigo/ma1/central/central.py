"""As contas da central de atendimento. Uso: python central.py"""
import sys
from datetime import datetime, timedelta

ABRE, FECHA = 8, 18                       # expediente, de segunda a sexta
PRAZOS = {"alta": 2 * 60, "média": 10 * 60, "baixa": 30 * 60}    # minutos de expediente
IMPACTOS = ["uma pessoa", "uma sala", "a escola"]
URGENCIAS = ["pode esperar", "atrapalha", "parou"]
OBRIGATORIOS = ["quem", "onde", "o_que_aparece", "desde_quando", "o_que_foi_feito", "quem_confirmou"]


def prioridade(impacto, urgencia):
    """Some as posições nas duas listas: 0 ou 1 é baixa, 2 é média, 3 ou 4 é alta. Valor fora da lista: ValueError."""
    raise NotImplementedError("escreva no Passo 4")


def abrir_expediente(quando):
    """O próximo momento em que há alguém atendendo. Se já há, devolve o mesmo."""
    if quando.hour >= FECHA:
        quando = (quando + timedelta(days=1)).replace(hour=ABRE, minute=0)
    elif quando.hour < ABRE:
        quando = quando.replace(hour=ABRE, minute=0)
    while quando.weekday() >= 5:
        quando = (quando + timedelta(days=1)).replace(hour=ABRE, minute=0)
    return quando


def vence(aberto, minutos):
    """Quando o prazo acaba, contando só o expediente."""
    raise NotImplementedError("escreva no Passo 4")


def falta_para_fechar(registro):
    """Os campos obrigatórios que não existem ou estão em branco, na ordem de OBRIGATORIOS."""
    raise NotImplementedError("escreva no Passo 9")


def main():
    aberto = datetime(2027, 8, 6, 17, 0)
    for impacto, urgencia in [("a escola", "parou"), ("uma sala", "atrapalha"), ("uma pessoa", "pode esperar")]:
        p = prioridade(impacto, urgencia)
        print(f"{impacto:11} {urgencia:13} {p:6} vence em {vence(aberto, PRAZOS[p]):%d/%m, %Hh%M}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
