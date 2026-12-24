# Lei de Ohm: calcula a corrente a partir da tensão e da resistência.
tensao = float(input("Tensão (V): ").replace(",", "."))
resistencia = float(input("Resistência (ohms): ").replace(",", "."))

corrente = tensao / resistencia          # em ampères
corrente_ma = corrente * 1000            # em miliampères

print(f"Corrente: {corrente:.4f} A = {corrente_ma:.1f} mA")
