"""O relógio da virada. Uso: python virada.py roteiro.json"""
import json
import sys


def minutos(hora):
    """ "17:30" vira 1050. """
    horas, resto = hora.split(":")
    return int(horas) * 60 + int(resto)


def hora(total):
    """1050 vira "17:30"."""
    return f"{total // 60:02d}:{total % 60:02d}"


def horarios(roteiro):
    """Para cada etapa, (começo, fim) em minutos. Uma etapa começa quando a última de que depende acaba."""
    raise NotImplementedError("escreva no Passo 3")


def hora_limite(roteiro):
    """Até que minuto dá para mandar voltar e ainda acabar no prazo."""
    raise NotImplementedError("escreva no Passo 3")


def avisos(roteiro):
    """O que está errado no plano, uma frase para cada coisa, nesta ordem:
    ninguém responde; a mesma pessoa em dois lugares; não acaba no prazo; decide tarde demais para voltar."""
    raise NotImplementedError("escreva no Passo 3")


def main():
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        roteiro = json.load(arquivo)
    quando = horarios(roteiro)
    for etapa in sorted(roteiro["etapas"], key=lambda e: quando[e["id"]]):
        comeco, fim = quando[etapa["id"]]
        print(f"{hora(comeco)} a {hora(fim)}  {etapa['id']}  {etapa['quem'] or '???':12} {etapa['o_que']}")
    print(f"\nMandar voltar, só até {hora(hora_limite(roteiro))}")
    problemas = avisos(roteiro)
    print("\n".join(problemas) if problemas else "O plano cabe")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
