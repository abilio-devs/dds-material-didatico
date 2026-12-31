// A API da lavanderia comunitária, de mentira. Guarda tudo na memória.
// Uso: node api-lavanderia.mjs
//
// GET  /api/maquinas                  200, a lista de máquinas
// POST /api/maquinas/2/usar           envia {"minutos": 30} ou {"minutos": 60}
//        200, a máquina, agora em uso
//        400, minutos que não existem
//        404, máquina que não existe
//        409, alguém chegou antes
import { createServer } from "node:http";

const maquinas = [
  { numero: 1, tipo: "lavar", situacao: "livre", liberaEm: null },
  { numero: 2, tipo: "lavar", situacao: "livre", liberaEm: null },
  { numero: 3, tipo: "secar", situacao: "em uso", liberaEm: daqui(20) },
];

function daqui(minutos) {
  const data = new Date(Date.now() + minutos * 60_000);
  return new Date(data.getTime() - data.getTimezoneOffset() * 60_000).toISOString().slice(0, 19);
}

function usar(numero, minutos) {
  const maquina = maquinas.find((uma) => uma.numero === numero);
  if (!maquina) {
    return [404, { status: 404 }];
  }
  if (minutos !== 30 && minutos !== 60) {
    return [400, { status: 400 }];
  }
  if (maquina.situacao === "em uso") {
    return [409, { status: 409 }];
  }
  maquina.situacao = "em uso";
  maquina.liberaEm = daqui(minutos);
  return [200, maquina];
}

createServer(async (pedido, resposta) => {
  let corpo = "";
  for await (const pedaco of pedido) {
    corpo += pedaco;
  }
  const uso = pedido.url.match(/^\/api\/maquinas\/(\d+)\/usar$/);
  let resultado = [404, { status: 404 }];
  if (pedido.method === "GET" && pedido.url === "/api/maquinas") {
    resultado = [200, maquinas];
  } else if (pedido.method === "POST" && uso) {
    try {
      resultado = usar(Number(uso[1]), JSON.parse(corpo).minutos);
    } catch {
      resultado = [400, { status: 400 }];
    }
  }
  console.log(`${pedido.method} ${pedido.url} ${resultado[0]}`);
  resposta.writeHead(resultado[0], { "Content-Type": "application/json" });
  resposta.end(JSON.stringify(resultado[1]));
}).listen(8080, "127.0.0.1", () => console.log("Lavanderia em http://127.0.0.1:8080"));
