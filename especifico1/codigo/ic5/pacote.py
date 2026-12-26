"""Abre os pacotes de 8 bytes da estação. O formato está no começo de pacote/sketch.ino."""
import struct

SEM_MEDIDA = -32768


def desempacotar(dados):
    """Recebe bytes e devolve um dicionário. Recusa com ValueError o que não confere."""
    # Dica: struct.unpack(">BBhBBBB", dados) devolve os sete campos. O > quer dizer byte alto primeiro.
    return {}


if __name__ == "__main__":
    print(desempacotar(bytes.fromhex(input("Pacote: "))))
