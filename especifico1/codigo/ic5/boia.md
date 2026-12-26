# O pacote da boia do lago

Sete bytes, com o byte alto primeiro:

| Byte | Campo | Como ler |
| --- | --- | --- |
| 0 | Número da boia | Sem sinal |
| 1 e 2 | Temperatura da água | Com sinal, em centésimos de grau |
| 3 e 4 | Altura da onda | Sem sinal, em centímetros. 65535 quer dizer sem medida |
| 5 | Bateria | Em décimos de volt |
| 6 | Conferência | A soma dos bytes 0 a 5, só o último byte |

Quatro mensagens recebidas, e o que a equipe da boia diz que mandou:

    0704D2002D252F   boia 7, 12,34 °C, onda de 45 cm, 3,7 V
    07FFCE000A2402   boia 7, −0,50 °C, onda de 10 cm, 3,6 V
    0704D2FFFF24FF   boia 7, 12,34 °C, onda sem medida, 3,6 V
    0704D2002D2500   chegou estragada: deve ser recusada
