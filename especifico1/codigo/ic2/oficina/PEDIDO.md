# O carrossel da praça

O seu Dito cuida de um carrossel antigo. Um eletricista já troca o motor por conta própria. O que ele quer de você é o **controle**: a luz, o tempo e a parada.

O que ele combinou:

- Um botão só. Parado, o aperto **começa** a volta. Rodando, o aperto **para** na hora.
- A volta dura 30 segundos e termina sozinha.
- Rodando, a luz (LED vermelho, pino 19) pisca 2 vezes por segundo. Parado, fica apagada.
- Depois de uma parada pelo botão, o carrossel só volta a rodar passados 5 segundos: gente ainda está descendo.
- Cada mudança escreve uma linha, com os segundos desde que a placa ligou:

    {"t_s":3,"evento":"comecou"}
    {"t_s":33,"evento":"terminou"}
    {"t_s":50,"evento":"parado"}
    {"t_s":52,"evento":"recusado"}

O botão está no pino 18. O `conferir_carrossel.py` confere a cópia do monitor.
Tudo é inventado para a aula. Num brinquedo de verdade, a parada de emergência corta a energia por um circuito próprio, e não depende de programa nenhum.
