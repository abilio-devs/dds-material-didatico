"""Resistor de base do transistor que aciona o relé (capítulo EL4).

Só usa o que a turma já viu: input, float, contas, f-string e if/elif/else.
"""

V_PINO = 3.3  # tensão do pino do ESP32 em HIGH (V)
V_BE = 0.7  # tensão entre base e emissor com o transistor conduzindo (V)
LIMITE_PINO_MA = 10  # regra da turma: no máximo 10 mA por pino

i_carga_ma = float(input("Corrente da carga no coletor (mA): "))
beta = float(input("Ganho mínimo do transistor (beta): "))
folga = float(input("Folga para garantir a saturação (3 a 5): "))

i_base_min_ma = i_carga_ma / beta
i_base_ma = i_base_min_ma * folga
r_base = (V_PINO - V_BE) / (i_base_ma / 1000)

print(f"Corrente de base mínima: {i_base_min_ma:.2f} mA")
print(f"Corrente de base com folga: {i_base_ma:.2f} mA")
print(f"Resistor de base para essa folga: {r_base:.0f} ohms")

r_usado = float(input("Resistor comercial que você vai usar (ohms): "))
i_base_real_ma = (V_PINO - V_BE) / r_usado * 1000
folga_real = i_base_real_ma / i_base_min_ma

print(f"Com {r_usado:.0f} ohms: corrente de base {i_base_real_ma:.2f} mA")
print(f"Folga real: {folga_real:.1f} vezes o mínimo")

if i_base_real_ma > LIMITE_PINO_MA:
    print("NÃO: corrente demais para o pino. Use um resistor maior.")
elif folga_real < 3:
    print("NÃO: pouca folga. O transistor pode não saturar e esquentar.")
else:
    print("OK: o transistor satura e o pino trabalha folgado.")
