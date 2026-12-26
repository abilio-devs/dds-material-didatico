const pedidos = [
  { ouvinte: "Bia", musica: "Maré alta" }, { ouvinte: "Davi", musica: "Trem das sete" },
  { ouvinte: "Bia", musica: "Trem das sete" }, { ouvinte: "Lia", musica: "Girassol" }
];
conferir("semRepetir", () => semRepetir(pedidos), ["Maré alta", "Trem das sete", "Girassol"]);
conferir("votos", () => votos(pedidos), { "Maré alta": 1, "Trem das sete": 2, "Girassol": 1 });
conferir("maisPedida", () => maisPedida(pedidos), "Trem das sete");
conferir("maisPedida: sem pedidos", () => maisPedida([]), null);
conferir("doOuvinte", () => doOuvinte(pedidos, "bia"), ["Maré alta", "Trem das sete"]);
