"""Capítulo EL7, Passo 1: quanto vale um degrau em 3,3 V."""
V_REF = 3.3

print("Bits  Valores   Passo (mV)")
for bits in [8, 10, 12, 16]:
    valores = 2**bits
    passo_mv = V_REF / (valores - 1) * 1000
    print(f"{bits:4}  {valores:7}   {passo_mv:9.3f}")
