// Fica no meio do caminho, entre a tela e a API, e atrapalha de propósito.
// Uso: node atrapalhar.mjs lento | erro | mudo
//   lento  demora 4 segundos para entregar cada resposta
//   erro   responde 503 a tudo, sem falar com a API
//   mudo   entrega o pedido à API e corta a conversa antes da resposta
import { createServer, request } from "node:http";

const modo = process.argv[2];
if (!["lento", "erro", "mudo"].includes(modo)) {
  console.error("Uso: node atrapalhar.mjs lento | erro | mudo");
  process.exit(2);
}

createServer((pedido, resposta) => {
  console.log(`${modo}: ${pedido.method} ${pedido.url}`);
  if (modo === "erro") {
    pedido.resume();
    resposta.writeHead(503).end();
    return;
  }
  const destino = { host: "127.0.0.1", port: 8080, path: pedido.url, method: pedido.method, headers: pedido.headers };
  const repasse = request(destino, (chegou) => {
    if (modo === "mudo") {
      chegou.resume();
      chegou.on("end", () => resposta.destroy());
      return;
    }
    setTimeout(() => {
      resposta.writeHead(chegou.statusCode, chegou.headers);
      chegou.pipe(resposta);
    }, 4000);
  });
  repasse.on("error", () => resposta.writeHead(502).end());
  pedido.pipe(repasse);
}).listen(8090, "127.0.0.1", () => console.log(`Atrapalhando (${modo}) em http://127.0.0.1:8090`));
