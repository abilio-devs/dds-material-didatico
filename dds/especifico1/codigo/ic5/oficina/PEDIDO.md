# O rio que sobe de noite

A dona Zefa representa uma comunidade na beira de um rio. Doze quilômetros acima, um sensor na ponte velha pode avisar quando a água sobe. Lá não há tomada, Wi-Fi nem sinal de celular.

O que ficou combinado:

- O sensor de distância fica debaixo da ponte e olha para a água. **Distância menor quer dizer rio mais alto.**
- Rio calmo: uma mensagem a cada **30 segundos** (na vida real, a cada 30 minutos). Com a água a **menos de 60 cm** do sensor, uma a cada **5 segundos**, começando na hora.
- Mensagem de 6 bytes, com o byte alto primeiro:

    | Byte | Campo |
    | --- | --- |
    | 0 | Número do sensor: 9 |
    | 1 e 2 | Sequência: começa em 1 e soma 1 a cada mensagem |
    | 3 e 4 | Distância em centímetros, sem sinal. 65535 quer dizer sem medida |
    | 5 | Soma dos bytes 0 a 4, só o último byte |

- O programa olha o rio uma vez por segundo e escreve cada mensagem no monitor, com a hora em milissegundos:

    {"t_ms":1000,"pacote":"09000100C8D2"}

O `conferir_rio.py` confere a cópia do monitor. Mostre o rio calmo, a subida, a volta ao calmo e uma mensagem sem medida.
Tudo é inventado para a aula. Alerta de enchente de verdade é assunto da Defesa Civil, com mais de um caminho de aviso.
