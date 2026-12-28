"""Capítulo EL4, Passo 2: a mesma decisão do ventilador, em Python."""

comando = input("Comando (L liga, D desliga): ").strip().upper()

if comando == "L":
    print("Ventilador LIGADO")
elif comando == "D":
    print("Ventilador DESLIGADO")
else:
    print(f"Comando desconhecido: {comando}")
