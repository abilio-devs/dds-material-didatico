# A cura dos queijos

A Dona Célia faz queijo artesanal. As peças ficam semanas num quarto fresco e úmido, a **cura**. Ela usa um termômetro de parede e um caderno. No mês passado, a refrigeração falhou de madrugada, e um lote se perdeu.

O que ela combinou com você:

- Temperatura boa: de 10 a 14 °C. Umidade boa: de 80 a 90%. Os limites valem como bons.
- Uma leitura fora é **atencao**. Três seguidas são **perigo**. Uma boa volta para **bom**.
- LED vermelho aceso só em **perigo**.
- Leitura que falhou não conta como boa nem como ruim: a contagem fica como estava.
- Uma linha a cada 5 segundos, assim:

    {"t_s":5,"temp_c":12.0,"umid_pct":85.0,"estado":"bom"}

- Se o sensor falhar: `{"erro":"dht"}`

Use o `diagram.json` e o `libraries.txt` da pasta `estacao`. O `conferir_queijo.py` confere a cópia do monitor.
Tudo é inventado para a aula. Na vida real, quem define as faixas é quem entende daquele queijo.
