"""Divisor de tensão do LDR: tensão e leitura esperadas (capítulo EL6)."""
VCC = 3.3        # tensão do ESP32, em volts
R_FIXO = 10_000  # resistor fixo do divisor, em ohms

# resistência do LDR em cada situação, em ohms (valores aproximados)
situacoes = {
    "lanterna no LDR": 1_000,
    "luz do laboratório": 5_000,
    "fim de tarde": 20_000,
    "LDR tapado com o dedo": 100_000,
    "escuro total": 1_000_000,
}

print(f"{'situação':22} {'LDR (Ω)':>9} {'tensão':>8} {'leitura':>8}")
for nome, r_ldr in situacoes.items():
    tensao = VCC * R_FIXO / (r_ldr + R_FIXO)
    leitura = round(tensao / VCC * 4095)
    print(f"{nome:22} {r_ldr:>9} {tensao:>6.2f} V {leitura:>8}")
