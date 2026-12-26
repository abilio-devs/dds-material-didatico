# O ninho da coruja

A bióloga Iara acompanha uma família de corujas num ninho de madeira, no alto de um poste. Ela não quer câmera: a luz e o barulho incomodam. Um sensor de distância no teto do ninho olha para baixo.

O que ela combinou:

- Ninho vazio, o fundo está a cerca de 50 cm. Com a coruja, a distância cai para uns 20.
- **Chegou** quando a mediana das 5 últimas medidas for **menor que 25** cm. **Saiu** quando for **maior que 35**. No meio, vale o que estava.
- Uma medida a cada 1 segundo. Leitura sem eco entra na janela como falha e não conta. Com menos de 3 boas, não se decide nada.
- Uma folha que passa voando não pode virar coruja.
- Uma linha por segundo, com o filtro e o estado, e o número de chegadas desde que ligou:

    {"t_s":6,"cm":50,"mediana":50,"no_ninho":0,"chegadas":0}

- Sem eco, `"cm":null`. Com menos de 3 boas, `"mediana":null`.

Use o `diagram.json` desta pasta. O `conferir_ninho.py` confere a cópia do monitor.
Tudo é inventado para a aula. Mexer em ninho de verdade exige autorização e alguém que saiba o que faz.
