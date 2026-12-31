// A API do cineclube, de mentira. Filmes inventados.
// Uso: node api-cineclube.mjs          Liga na porta 8080.
//
// GET /api/filmes          200, a lista
// GET /api/filmes/3        200, um filme          404, não existe
//
// O combinado com quem fez a API:
//   { id: número, titulo: texto, ano: número, minutos: número,
//     sala: "azul" | "verde", quando: texto, lugares: número, sinopse: texto ou null }
import { createServer } from "node:http";

const filmes = [
  { id: 1, titulo: "A ponte de papel", ano: 2019, minutos: 95, sala: "azul", quando: "2027-10-22T19:00:00", lugares: 12, sinopse: "Duas irmãs constroem uma ponte que ninguém pediu." },
  { id: 2, titulo: "Vento de domingo", ano: 2008, minutos: 110, sala: "verde", quando: "2027-10-22T20:00:00", lugares: 0, sinopse: null },
  { id: 3, titulo: "O carteiro atrasado", ano: 1987, minutos: 81, sala: "azul", quando: "2027-10-29T19:00:00", lugares: 30, sinopse: "Uma carta chega quarenta anos depois." },
];
const surpresa = { id: 4, titulo: "Três luas", ano: "2015", minutos: 102, sala: "lilás", quando: "2027-10-29T21:00:00", lugares: 8, sinopse: null };

// Com a palavra surpresa no fim, entra um filme cadastrado de outro jeito.
if (process.argv[2] === "surpresa") {
  filmes.push(surpresa);
}

createServer((pedido, resposta) => {
  const um = pedido.url.match(/^\/api\/filmes\/(\d+)$/);
  const corpo = pedido.url === "/api/filmes" ? filmes : um && filmes.find((filme) => filme.id === Number(um[1]));
  resposta.writeHead(corpo ? 200 : 404, { "Content-Type": "application/json" });
  resposta.end(JSON.stringify(corpo || { status: 404, detail: "Este filme não está em cartaz." }));
}).listen(8080, "127.0.0.1", () => console.log("Cineclube em http://127.0.0.1:8080"));
