"""Uma estação de mentira conta o dia do dia.csv, em 10 segundos. Uso: python dia.py. Pronto."""
import csv
import json
import secrets
import time

from conexao import BROKER, EQUIPE, PORTA, novo_cliente

if __name__ == "__main__":
    cliente = novo_cliente("dia")
    cliente.connect(BROKER, PORTA)
    cliente.loop_start()
    partida = secrets.randbelow(1000000)
    with open("dia.csv", encoding="utf-8", newline="") as arquivo:
        for seq, linha in enumerate(csv.DictReader(arquivo), 1):
            if linha["cena"]:
                print("--", linha["cena"], flush=True)
            leitura = {"id": "estacao-lab2", "partida": partida, "seq": seq, "medido_em": int(time.time()) - int(linha["atraso_s"]),
                       "qualidade": linha["qualidade"], "sala": "Lab 2", "temp_c": float(linha["temp_c"])}
            envio = cliente.publish(f"escola/{EQUIPE}/lab2/leitura", json.dumps(leitura, ensure_ascii=False), qos=1)
            envio.wait_for_publish(5)
            time.sleep(0.5)
    cliente.loop_stop()
    cliente.disconnect()
