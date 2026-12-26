"""Que portas estão abertas NESTE computador? Só olha para 127.0.0.1, e não mude isso."""
import socket

CONHECIDAS = {22: "SSH", 80: "HTTP", 443: "HTTPS", 1883: "MQTT", 5432: "PostgreSQL", 8080: "o seu servidor"}


def aberta(porta):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tentativa:
        tentativa.settimeout(0.3)
        return tentativa.connect_ex(("127.0.0.1", porta)) == 0


if __name__ == "__main__":
    for porta, nome in CONHECIDAS.items():
        print(f"{porta:5}  {'ABERTA ' if aberta(porta) else 'fechada'}  {nome}")
