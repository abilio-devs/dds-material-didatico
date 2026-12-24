# consumo.py: corrente e energia de um equipamento, a partir da etiqueta
print("=== Consumo pela etiqueta ===")
nome = input("Equipamento: ")
potencia = float(input("Potência na etiqueta (W): "))
tensao = float(input("Tensão da tomada (V): "))
horas = float(input("Horas ligado por dia: "))
dias = float(input("Dias de uso no mês: "))
quantidade = float(input("Quantos iguais no laboratório: "))
tarifa = 0.80  # reais por kWh: valor de exemplo, confira na conta de luz

corrente = potencia / tensao
energia = potencia * horas * dias / 1000 * quantidade
custo = energia * tarifa

print("Equipamento:", nome)
print("Corrente de cada um:", round(corrente, 2), "A")
print("Energia no mês, todos juntos:", round(energia, 1), "kWh")
print("Custo estimado no mês: R$", round(custo, 2))
