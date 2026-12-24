"""Capítulo EL9: contas dos meios de transmissão."""

C = 300_000_000  # velocidade da luz no vácuo e no ar (m/s), arredondada
BITS_POR_CARACTERE = 10  # serial 8N1: 1 de início + 8 de dado + 1 de parada


def comprimento_onda_m(frequencia_hz):
    """Comprimento de onda em metros: lambda = c / f."""
    return C / frequencia_hz


def tempo_serial_s(caracteres, baud):
    """Tempo, em segundos, para mandar os caracteres numa serial 8N1."""
    return caracteres * BITS_POR_CARACTERE / baud


if __name__ == "__main__":
    for nome, f in [("Rádio FM", 100e6), ("Wi-Fi 2,4 GHz", 2.4e9),
                    ("Wi-Fi 5 GHz", 5e9)]:
        print(f"{nome:14} {comprimento_onda_m(f) * 100:8.1f} cm")
    for baud in [9600, 115200]:
        t = tempo_serial_s(52, baud)
        print(f"Linha de 52 caracteres a {baud:6} baud: {t * 1000:5.1f} ms")
