"""Bate na porta do SEU sistema como um desconhecido, sem senha.
Uso: python espiar.py https://o-nome-de-voces.onrender.com"""
import sys
import urllib.error
import urllib.request

# O que um desconhecido tenta, e o que ele deve receber.
VISITAS = [("/saude", 200), ("/", 401), ("/api/chamados", 401), ("/api/chamados/1", 401),
           ("/banco.properties", 401), ("/.env", 401), ("/.git/config", 401), ("/registro.log", 401)]


def visitar(endereco):
    """O código da resposta, ou o motivo de não haver resposta. Espera até 2 minutos: a casa pode estar dormindo."""
    try:
        with urllib.request.urlopen(endereco, timeout=120) as resposta:
            return resposta.status
    except urllib.error.HTTPError as erro:
        return erro.code
    except OSError as erro:
        return f"sem resposta ({erro})"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    base, ruins = sys.argv[1].rstrip("/"), 0
    if not base.startswith("https://") and "127.0.0.1" not in base and "localhost" not in base:
        print("RUIM  o endereço não é https: a senha viajaria aberta")
        ruins += 1
    for caminho, esperado in VISITAS:
        veio = visitar(base + caminho)
        ruins += veio != esperado
        print(f"{'ok   ' if veio == esperado else 'RUIM '} {caminho:<20} esperado {esperado}, veio {veio}")
    print("\nOK: um desconhecido não vê nada" if ruins == 0 else f"\n{ruins} para resolver")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
