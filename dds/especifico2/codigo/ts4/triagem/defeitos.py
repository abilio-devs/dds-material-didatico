"""Confere a triagem e diz se a versão pode sair. Uso: python defeitos.py [defeitos.csv]"""
import csv
import sys
from collections import Counter
from pathlib import Path

GRAVIDADES = ("impede", "atrapalha", "detalhe")
PRIORIDADES = ("agora", "nesta versão", "depois")
PERMITIDAS = {
    "novo": ("aceito", "recusado", "repetido", "falta informação"),
    "falta informação": ("novo", "recusado"),
    "aceito": ("em conserto", "adiado"),
    "adiado": ("aceito",),
    "em conserto": ("conferir",),
    "conferir": ("fechado", "aceito"),
    "fechado": ("aceito",),
    "recusado": ("novo",),
    "repetido": ("novo",),
}
ENCERRADAS = ("fechado", "recusado", "repetido")


def etapas(defeito):
    """O histórico "novo>aceito>em conserto" vira uma lista."""
    return [etapa.strip() for etapa in defeito["historico"].split(">")]


def passo_errado(historico):
    """O primeiro par (de, para) que não é permitido, ou None. Todo histórico começa em "novo"."""
    return None   # TODO: escreva aqui


def reaberto(historico):
    """Quantas vezes o conserto voltou: de "conferir" ou de "fechado" para "aceito"."""
    return 0   # TODO: escreva aqui


def pode_sair(defeitos):
    """A versão sai quando nenhum defeito que impede continua sem encerrar."""
    return True   # TODO: escreva aqui


def problemas(defeitos):
    """Uma frase para cada coisa por arrumar."""
    codigos, lista = {d["id"] for d in defeitos}, []
    for defeito in defeitos:
        codigo, agora = defeito["id"], etapas(defeito)[-1]
        errado = passo_errado(etapas(defeito))
        if errado:
            lista.append(f"{codigo}: não se vai de {errado[0] or 'lugar nenhum'} para {errado[1]}")
        if agora == "novo":
            lista.append(f"{codigo}: ainda sem triagem")
        if agora == "repetido" and defeito["igual_a"] not in codigos - {codigo}:
            lista.append(f"{codigo}: repetido de qual?")
        if agora in ("recusado", "adiado", "falta informação") and not defeito["motivo"].strip():
            lista.append(f"{codigo}: {agora} sem motivo")
        if agora not in ("novo", "recusado", "repetido", "falta informação"):
            if defeito["gravidade"] not in GRAVIDADES:
                lista.append(f"{codigo}: sem gravidade")
            if defeito["prioridade"] not in PRIORIDADES:
                lista.append(f"{codigo}: sem prioridade")
    return lista


def main():
    arquivo = Path(sys.argv[1] if len(sys.argv) > 1 else "defeitos.csv")
    with arquivo.open(encoding="utf-8-sig", newline="") as aberto:
        defeitos = list(csv.DictReader(aberto, delimiter=";"))
    print("Situação:", dict(Counter(etapas(d)[-1] for d in defeitos)))
    print("Gravidade:", dict(Counter(d["gravidade"] or "sem" for d in defeitos)))
    print("Consertos que voltaram:", sum(reaberto(etapas(d)) for d in defeitos))
    lista = problemas(defeitos)
    print("\n" + ("\n".join("ARRUME  " + frase for frase in lista) or "OK: triagem completa"))
    print("A versão", "pode sair" if pode_sair(defeitos) else "NÃO pode sair: há defeito que impede")
    return 1 if lista else 0


if __name__ == "__main__":
    sys.exit(main())
