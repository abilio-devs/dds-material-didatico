// A mesma pergunta, "qual é o tipo?", aparece em três lugares.
export function preco(tipo, quilos) {
  if (tipo === "correio") {
    return 12 + quilos * 2;
  } else if (tipo === "moto") {
    return 9 + quilos * 3;
  } else if (tipo === "retirada") {
    return 0;
  }
  throw new Error(`tipo desconhecido: ${tipo}`);
}

export function dias(tipo) {
  if (tipo === "correio") {
    return 5;
  } else if (tipo === "moto") {
    return 1;
  } else if (tipo === "retirada") {
    return 0;
  }
  throw new Error(`tipo desconhecido: ${tipo}`);
}

export function rotulo(tipo) {
  if (tipo === "correio") {
    return "Pelo correio";
  } else if (tipo === "moto") {
    return "De moto";
  } else if (tipo === "retirada") {
    return "Você retira";
  }
  throw new Error(`tipo desconhecido: ${tipo}`);
}
