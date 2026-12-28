# A ponte levadiça do parque

O seu Abel cuida de um parque com um lago. Uma ponte pequena sobe para os pedalinhos passarem. Hoje, dois funcionários puxam uma corda.

O que ele combinou:

- Um botão. Aperta, a ponte muda de lado: se está baixa (0 grau), sobe para 80; se está alta, desce. Aperto durante o aviso ou o movimento é ignorado.
- Antes de qualquer movimento, a luz vermelha pisca por **3 segundos**. Ela continua piscando até a ponte chegar.
- A ponte anda **1 grau a cada 30 ms**, nunca de uma vez.
- Um sensor de distância olha a passagem. Com alguém a **menos de 50 cm** (mediana de 5 medidas, uma a cada 100 ms), a ponte **para onde está** e espera. Sem medida confiável, para também.
- Uma linha por segundo e uma linha por evento:

    {"t_ms":4000,"graus":12,"gente_cm":80}
    {"evento":"aviso","t_ms":2000}
    {"evento":"chegou","graus":80,"t_ms":7430}

- Sem medida, `"gente_cm":null`.

O `conferir_ponte.py` confere a cópia do monitor. Mostre: subida, descida, parada com gente e parada sem medida.
O pedido é inventado para a aula. Ponte de verdade tem projeto de engenharia, trava mecânica e norma própria. Programa nenhum substitui isso.
