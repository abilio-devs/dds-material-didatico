"""Tabela-verdade do alarme do laboratório (capítulo EL5).

Regra: o buzzer toca quando o alarme está armado E
(a porta está aberta OU o sensor de presença detecta alguém).
"""

print("armado porta presenca | buzzer")
print("-" * 30)
for armado in (0, 1):
    for porta in (0, 1):
        for presenca in (0, 1):
            buzzer = int(armado and (porta or presenca))
            print(f"  {armado}      {porta}      {presenca}     |   {buzzer}")
