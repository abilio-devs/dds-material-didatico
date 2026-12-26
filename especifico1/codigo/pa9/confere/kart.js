const voltas = [48.2, 45.9, 46.4, 45.9];
conferir("melhorVolta", () => melhorVolta(voltas), 45.9);
conferir("melhorVolta: a lista não muda", () => { melhorVolta(voltas); return voltas; }, [48.2, 45.9, 46.4, 45.9]);
conferir("melhorVolta: sem nenhuma volta", () => melhorVolta([]), null);
conferir("abaixoDe", () => abaixoDe(voltas, 46), [45.9, 45.9]);
conferir("emTexto: 75.3", () => emTexto(75.3), "1:15.3");
conferir("emTexto: zero à esquerda nos segundos", () => emTexto(62), "1:02.0");
conferir("emTexto: menos de um minuto", () => emTexto(45.9), "0:45.9");
