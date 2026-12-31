"""O totem da rodoviária. Uso: python totem.py 14:30"""
import sys

PARTIDAS = [("14:30", "Sorocába"), ("9:05", "Campinas"), ("18:00", "Santos"), ("22:15", "Bauru")]


def minutos(hora):
    """14:30 vira 870."""
    horas, resto = hora.split(":")
    return int(horas) * 60 + int(resto)


def proximos(agora, partidas):
    """As linhas da tela, da mais próxima para a mais distante."""
    linhas = []
    for hora, destino in sorted(partidas):
        falta = minutos(hora) - minutos(agora)
        if falta > 0:
            linhas.append(f"{hora:>5}  {destino}{'  EMBARQUE' if falta < 10 else ''}")
    linhas[0] = linhas[0] + "  <- próximo"
    return linhas


if __name__ == "__main__":
    print("\n".join(proximos(sys.argv[1], PARTIDAS)))
