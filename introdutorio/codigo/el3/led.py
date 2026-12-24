# led.py: resistor do LED de "ligado" com diodo de proteção (capítulo EL3)

tensao_fonte = 5.0  # V do pino 5V do ESP32 (vem do USB)
queda_diodo = 0.7  # V no diodo 1N4007, polarizado direto
queda_led = 2.0  # V no LED vermelho (confira no datasheet)
corrente_led = 0.010  # A (10 mA)

tensao_resistor = tensao_fonte - queda_diodo - queda_led
resistor = tensao_resistor / corrente_led
print("Sobra para o resistor:", round(tensao_resistor, 2), "V")
print("Resistor calculado:", round(resistor), "ohms")

resistor_comercial = 220  # ohms, o valor comercial mais perto
corrente_real = tensao_resistor / resistor_comercial
potencia = tensao_resistor * corrente_real
print("Com", resistor_comercial, "ohms a corrente fica em",
      round(corrente_real * 1000, 1), "mA")
print("Potência no resistor:", round(potencia * 1000), "mW")
