"""O sensor do Lab 2, de mentira na medida e de verdade na conversa. Pronto. Uso: python sensor.py tarde.csv"""
import csv
import sys
import time
from datetime import datetime
from pathlib import Path

from caixa import Caixa
from entrega import esvaziar, montar, postar
from vigia import Vigia

LIMITE = 28.0
SEGUNDOS = 1        # entre uma medida e outra. No teto de verdade, seriam 60


def ler_env(arquivo=".env"):
    linhas = Path(arquivo).read_text(encoding="utf-8").splitlines()
    return dict(linha.strip().split("=", 1) for linha in linhas if "=" in linha and not linha.startswith("#"))


def main():
    env = ler_env()
    vigia, caixa = Vigia(LIMITE), Caixa("caixa.json")
    tentar_em = 0

    def enviar(aviso):
        return postar(env["API"], env["CHAVE"], aviso)

    with open(sys.argv[1], encoding="utf-8") as arquivo:
        medidas = [float(linha["temp_c"]) for linha in csv.DictReader(arquivo)]
    while medidas or caixa.avisos:
        if medidas:
            valor = medidas.pop(0)
            print(f"{valor:.1f} °C")
            if vigia.olhar(valor):
                caixa.guardar(montar(valor, LIMITE, datetime.now().astimezone()))
        if caixa.avisos and time.monotonic() >= tentar_em:
            tentar_em = time.monotonic() + esvaziar(caixa, enviar)
        time.sleep(SEGUNDOS)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("parou. O que está na caixa continua lá.")
