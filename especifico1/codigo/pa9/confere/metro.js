const linha7 = ["Praça", "Mercado", "Museu", "Porto", "Farol"];
conferir("proxima: indo", () => proxima(linha7, "Mercado", 1), "Museu");
conferir("proxima: voltando", () => proxima(linha7, "Mercado", -1), "Praça");
conferir("proxima: no fim da linha", () => proxima(linha7, "Farol", 1), null);
conferir("proxima: no começo, voltando", () => proxima(linha7, "Praça", -1), null);
conferir("paradas: não importa o sentido", () => [paradas(linha7, "Praça", "Porto"), paradas(linha7, "Porto", "Praça")], [3, 3]);
conferir("paradas: estação que não existe", () => paradas(linha7, "Praça", "Lua"), -1);
conferir("trajeto", () => trajeto(linha7, "Porto", "Mercado"), "Porto > Museu > Mercado");
