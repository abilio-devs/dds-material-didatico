"""Contas para escolher um caminho sem fio."""
from math import ceil, log10

LUZ_KM_POR_S = 299_792


def tempo_no_ar_ms(tamanho, sf):
    """Quanto dura uma mensagem LoRa de 125 kHz, com os 13 bytes de cabeçalho do LoRaWAN. Pronta."""
    simbolo = 2 ** sf / 125
    lento = 1 if sf >= 11 else 0
    blocos = ceil((8 * (tamanho + 13) - 4 * sf + 44) / (4 * (sf - 2 * lento)))
    return (8 + 4.25 + 8 + max(blocos, 0) * 5) * simbolo


def perda_db(km, mhz):
    """Perda no espaço livre: 32,44 + 20 log10(km) + 20 log10(MHz)."""
    return 0.0


def sobra_db(potencia_dbm, perda, sensibilidade_dbm):
    """O que chega menos o mínimo que o receptor entende. Negativo: não chega."""
    return 0.0


def bateria_dias(mah, dormindo_ma, enviando_ma, ms_por_envio, envios_por_dia):
    """Dias que a bateria dura, dormindo o tempo todo e acordando só para enviar."""
    return 0.0


def ida_e_volta_ms(km):
    """O tempo mínimo de uma pergunta e uma resposta por um satélite a tantos quilômetros de altura."""
    return 0.0


if __name__ == "__main__":
    for sf in (7, 9, 12):
        ar = tempo_no_ar_ms(8, sf)
        print(f"SF{sf}: {ar:7.1f} ms no ar, bateria {bateria_dias(2400, 0.02, 120, ar, 96):6.0f} dias")
    for nome, km, mhz, potencia, minimo in (("Wi-Fi", 0.1, 2440, 20, -80), ("Wi-Fi", 2, 2440, 20, -80), ("LoRa SF12", 10, 915, 14, -137)):
        print(f"{nome}, {km} km: sobra {sobra_db(potencia, perda_db(km, mhz), minimo):.0f} dB")
    for nome, km in (("satélite baixo", 550), ("satélite geoestacionário", 35_786)):
        print(f"{nome}: {ida_e_volta_ms(km):.0f} ms")
