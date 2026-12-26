# A fábrica de giz da dona Norma

O giz sai da forma mole e passa por um secador. Se seca demais, quebra na caixa. Se seca de menos, vira farelo na lousa. Hoje, uma pessoa anota os números numa prancheta, de hora em hora.

A máquina é nova e se descreve por OPC UA. Ligue-a com:

    python maquina.py oficina

O que entregar nesta pasta:

1. O `pontos.csv`, com o que coletar e a faixa morta de cada ponto. O começo já está lá.
2. A coleta e a conferência, com a máquina ligada em outro terminal:

       python coletor.py oficina 20
       python conferir_coleta.py oficina

3. O `ficha.md`: cada ponto, a unidade, a faixa, a faixa morta que você escolheu e o motivo.

O `maquina.json` é a máquina: não mude. Tudo é inventado para a aula.
