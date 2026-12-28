"""Faz o papel da estação, com os tropeços da vida real. Uso: python estacao_falsa.py [cair]. Pronto."""
import json
import os
import random
import sys
import time

from conexao import BROKER, EQUIPE, PORTA, novo_cliente

BASE = f"escola/{EQUIPE}/lab2"

if __name__ == "__main__":
    estacao = novo_cliente("falsa")
    estacao.will_set(f"{BASE}/estado", "offline", qos=1, retain=True)
    estacao.connect(BROKER, PORTA, keepalive=5)
    estacao.loop_start()
    estacao.publish(f"{BASE}/estado", "online", qos=1, retain=True)
    partida = random.randrange(1, 100000)
    for seq in (1, 2, 2, 3, 6, 7):         # a 2 vai repetida, e a 4 e a 5 se perdem
        leitura = {"id": "estacao-lab2", "partida": partida, "seq": seq, "temp_c": 28.5 + seq / 10}
        estacao.publish(f"{BASE}/leitura", json.dumps(leitura), qos=1)
        time.sleep(0.5)
    estacao.publish(f"{BASE}/leitura", '{"id":"estacao-lab2","sala":"La', qos=1).wait_for_publish(5)
    if "cair" in sys.argv:
        print("Caindo sem me despedir", flush=True)
        os._exit(1)                        # como puxar a tomada
    estacao.publish(f"{BASE}/estado", "offline", qos=1, retain=True).wait_for_publish(5)
    estacao.disconnect()
    estacao.loop_stop()
    print("Tchau")
