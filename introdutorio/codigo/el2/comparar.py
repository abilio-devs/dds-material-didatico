# Medido x calculado: o erro de cada medida, em porcentagem.
i_calc = float(input("Corrente calculada (mA): ").replace(",", "."))
i_med = float(input("Corrente medida (mA): ").replace(",", "."))
vr_calc = float(input("Tensão no resistor, calculada (V): ").replace(",", "."))
vr_med = float(input("Tensão no resistor, medida (V): ").replace(",", "."))
vled_calc = float(input("Tensão no LED, calculada (V): ").replace(",", "."))
vled_med = float(input("Tensão no LED, medida (V): ").replace(",", "."))

erro_i = (i_med - i_calc) / i_calc * 100
erro_vr = (vr_med - vr_calc) / vr_calc * 100
erro_vled = (vled_med - vled_calc) / vled_calc * 100

print(f"Corrente:          erro de {erro_i:.1f}%")
print(f"Tensão no resistor: erro de {erro_vr:.1f}%")
print(f"Tensão no LED:     erro de {erro_vled:.1f}%")
print(f"Soma das tensões medidas: {vr_med + vled_med:.2f} V")
