# Resistor do LED: calcula o resistor e confere o valor comercial escolhido.
fonte = float(input("Tensão da fonte (V): ").replace(",", "."))
tensao_led = float(input("Tensão direta do LED (V): ").replace(",", "."))
corrente_ma = float(input("Corrente desejada (mA): ").replace(",", "."))

sobra = fonte - tensao_led               # a tensão que fica no resistor
corrente = corrente_ma / 1000            # mA -> A
r_ideal = sobra / corrente
print(f"Tensão no resistor: {sobra:.2f} V")
print(f"Resistor calculado: {r_ideal:.0f} ohms")

r_comercial = float(input("Resistor comercial escolhido (ohms): "))
corrente_real = sobra / r_comercial
potencia = sobra * corrente_real         # P = V x I, no resistor
print(f"Corrente com {r_comercial:.0f} ohms: {corrente_real * 1000:.1f} mA")
print(f"Potência no resistor: {potencia * 1000:.1f} mW")
