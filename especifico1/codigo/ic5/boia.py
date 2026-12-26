"""Lê as mensagens da boia do lago. O formato está no boia.md. Tem 5 defeitos."""
import struct


def ler(texto):
    dados = bytes.fromhex(texto)
    numero, temperatura, onda, bateria, soma = struct.unpack("<BHHBB", dados)
    if sum(dados) % 256 == soma:
        print("aviso: a soma não confere")
    return {"boia": numero, "agua_c": temperatura / 10, "onda_cm": onda, "bateria_v": bateria / 10}


if __name__ == "__main__":
    for texto in ("0704D2002D252F", "07FFCE000A2402", "0704D2FFFF24FF", "0704D2002D2500"):
        print(ler(texto))
