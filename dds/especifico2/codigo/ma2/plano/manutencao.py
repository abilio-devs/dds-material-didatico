"""O plano de manutenção em números. Uso: python manutencao.py AAAA-MM-DD   (o dia que vale como hoje)"""
import csv
import sys
from datetime import date, timedelta

AVISO = 180    # dias para começar a planejar a troca de uma peça


def ler(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo, delimiter=";"))


def situacao(fim_do_suporte, hoje):
    """ "sem data" se veio vazio; "vencido" se o dia já passou; "planejar" se faltam até AVISO dias; senão, "em dia". """
    raise NotImplementedError("escreva no Passo 3")


def proxima(tarefa, hoje):
    """O dia da próxima vez. Tarefa que nunca foi feita, ou que atrasou, é para hoje."""
    raise NotImplementedError("escreva no Passo 6")


def calendario(tarefas, hoje, dias):
    """[(dia, nome)] em ordem, de hoje até hoje + dias. Uma tarefa semanal aparece várias vezes."""
    raise NotImplementedError("escreva no Passo 6")


def horas_por_mes(tarefas):
    """Quantas horas o plano pede num mês de 30 dias, com uma casa decimal."""
    raise NotImplementedError("escreva no Passo 6")


def main():
    hoje = date.fromisoformat(sys.argv[1])
    print("AS PEÇAS")
    for peca in ler("inventario.csv"):
        print(f"  {situacao(peca['fim_do_suporte'], hoje):9} {peca['peca']} {peca['versao']}")
    tarefas = ler("tarefas.csv")
    print("\nOS PRÓXIMOS 30 DIAS")
    for dia, nome in calendario(tarefas, hoje, 30):
        print(f"  {dia:%d/%m}  {nome}")
    print(f"\nPor mês: {horas_por_mes(tarefas)} hora(s)")
    sem_dono = [t["tarefa"] for t in tarefas if not t["dono"]]
    if sem_dono:
        print("Sem dono:", ", ".join(sem_dono))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
