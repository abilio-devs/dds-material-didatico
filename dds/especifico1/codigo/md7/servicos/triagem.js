// Serviço de triagem em JavaScript, com Node. Rode: node triagem.js
const http = require("node:http");

function triar(salaInteira, impede) {
  if (salaInteira) return { prioridade: "alta", horas: 2 };
  if (impede) return { prioridade: "média", horas: 24 };
  return { prioridade: "baixa", horas: 120 };
}

function responder(corpo) {
  let pedido;
  try {
    pedido = JSON.parse(corpo);
  } catch {
    return [400, { erro: "envie sala_inteira e impede" }];
  }
  const { sala_inteira: sala, impede } = pedido ?? {};
  if (typeof sala !== "boolean" || typeof impede !== "boolean") {
    return [400, { erro: "sala_inteira e impede são true ou false" }];
  }
  return [200, triar(sala, impede)];
}

const servidor = http.createServer((pedido, resposta) => {
  let corpo = "";
  pedido.on("data", (parte) => (corpo += parte));
  pedido.on("end", () => {
    const [codigo, conteudo] = responder(corpo);
    resposta.writeHead(codigo, { "Content-Type": "application/json; charset=utf-8" });
    resposta.end(JSON.stringify(conteudo));
  });
});

servidor.listen(8002, "localhost", () => console.log("Node em http://localhost:8002"));
