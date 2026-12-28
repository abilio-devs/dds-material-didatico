"""Publica uma mensagem. Uso: python publicar.py TOPICO TEXTO [guardar]. Pronto."""
import sys

from conexao import BROKER, PORTA, novo_cliente

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("Uso: python publicar.py TOPICO TEXTO [guardar]")
    cliente = novo_cliente("publica")
    cliente.connect(BROKER, PORTA)
    cliente.loop_start()
    cliente.publish(sys.argv[1], sys.argv[2], qos=1, retain="guardar" in sys.argv[3:]).wait_for_publish(5)
    cliente.disconnect()
    cliente.loop_stop()
