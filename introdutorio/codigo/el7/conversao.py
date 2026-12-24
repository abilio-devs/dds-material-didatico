"""Capítulo EL7: do número bruto do ADC à grandeza física.

As mesmas funções existem no ESP32, em C++ (estacao_ad.ino).
"""
import math

MAXIMO = 4095  # 12 bits: leituras de 0 a 4095
V_REF = 3.3  # tensão que corresponde ao 4095, no modelo simples (V)
BETA = 3950  # constante B do NTC, do datasheet (K)


def bruto_para_volts(bruto):
    """Converte a leitura bruta (0 a 4095) em volts (0 a 3,3 V)."""
    return bruto * V_REF / MAXIMO


def luz_pct(bruto, escuro, claro):
    """Converte a leitura do LDR em % de luz, pela calibração de dois pontos.

    escuro e claro são as leituras brutas anotadas com o LDR tapado e
    com luz máxima. Funciona nos dois sentidos do divisor de tensão.
    """
    pct = (bruto - escuro) * 100 / (claro - escuro)
    if pct < 0:
        return 0.0
    if pct > 100:
        return 100.0
    return pct


def ntc_celsius(bruto):
    """Converte a leitura do módulo NTC (10 kΩ a 25 °C) em °C.

    O NTC fica entre o pino e o GND; o resistor de 10 kΩ, entre o 3,3 V
    e o pino. Devolve None se a leitura for 0 ou 4095 (fio solto ou curto).
    """
    if bruto <= 0 or bruto >= MAXIMO:
        return None
    razao = bruto / (MAXIMO - bruto)  # resistência do NTC ÷ 10 kΩ
    kelvin = 1 / (math.log(razao) / BETA + 1 / 298.15)
    return kelvin - 273.15
