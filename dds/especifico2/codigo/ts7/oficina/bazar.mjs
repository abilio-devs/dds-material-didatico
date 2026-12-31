// O bazar da paróquia, na porta 8096. Guarda tudo na memória. Uso: node bazar.mjs
import { createServer } from "node:http";

const PECAS = Array.from({ length: 60 }, (_, i) => ({
  numero: i + 1,
  nome: ["Casaco", "Panela", "Livro", "Abajur", "Bola"][i % 5] + ` ${i + 1}`,
  preco: 5 + (i * 7) % 40,
}));
const reservas = [{ peca: 3, nome: "Zuleide", telefone: "0000-0001", preco: PECAS[2].preco }];
const recados = [{ nome: "Zuleide", texto: "O bazar abre às 8h." }];

const PAGINA = `<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bazar da paróquia</title>
<style>
  body { font: 18px/1.5 system-ui, sans-serif; max-width: 720px; margin: 24px auto; padding: 0 16px; color: #1b2733; background: #fff; }
  li { margin: 8px 0; }
  .preco { color: #b0b8c2; }
  input, button, select { font: inherit; padding: 6px 10px; }
</style>
</head>
<body>
<main>
<h1>Bazar da paróquia</h1>
<img src="/cartaz.svg" width="320" height="80">
<h2>Reservar</h2>
<form id="reserva">
  <p><label>Seu nome <input name="nome"></label></p>
  <p><label>Telefone <input name="telefone"></label></p>
  <p><label>Peça <select name="peca"></select></label></p>
  <button>Reservar</button>
</form>
<p role="status" id="aviso"></p>
<h2>Recados</h2>
<ul id="recados"></ul>
<form id="recado">
  <p><label>Recado <input name="texto"></label></p>
  <button>Deixar recado</button>
</form>
<h2>Peças</h2>
<ul id="pecas"></ul>
</main>
<script src="/tela.js"></script>
</body>
</html>`;

const TELA = `
const um = (seletor) => document.querySelector(seletor);
const mandar = (endereco, corpo) => fetch(endereco, {
  method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo),
}).then((resposta) => resposta.json());
let pecas = [];

async function mostrarPecas() {
  pecas = await (await fetch("/api/pecas")).json();
  um("#pecas").replaceChildren(...pecas.map((peca) => {
    const item = document.createElement("li");
    const preco = document.createElement("span");
    preco.className = "preco";
    preco.textContent = "R$ " + peca.preco;
    item.append(peca.nome + " ", preco);
    return item;
  }));
  um("select").replaceChildren(...pecas.map((peca) => new Option(peca.nome, peca.numero)));
}

async function mostrarRecados() {
  const recados = await (await fetch("/api/recados")).json();
  um("#recados").replaceChildren(...recados.map((recado) => {
    const item = document.createElement("li");
    item.innerHTML = recado.texto;
    return item;
  }));
}

um("#reserva").addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const { nome, telefone, peca } = Object.fromEntries(new FormData(evento.target));
  const escolhida = pecas.find((outra) => outra.numero === Number(peca));
  const resposta = await mandar("/api/reservas", { nome, telefone, peca: Number(peca), preco: escolhida.preco });
  um("#aviso").textContent = resposta.aviso;
});

um("#recado").addEventListener("submit", async (evento) => {
  evento.preventDefault();
  await mandar("/api/recados", { texto: new FormData(evento.target).get("texto") });
  evento.target.reset();
  await mostrarRecados();
});

mostrarPecas();
mostrarRecados();
`;

const CARTAZ = `<svg xmlns="http://www.w3.org/2000/svg" width="320" height="80"><rect width="320" height="80" fill="#154193"/>
<text x="16" y="50" font-size="26" fill="#fff">Sábado, das 8h às 12h</text></svg>`;

/** Põe as peças em ordem de preço. */
function vitrine() {
  let pecas = [];
  for (let volta = 0; volta < 400; volta++) {
    pecas = structuredClone(PECAS).sort((a, b) => a.preco - b.preco);
  }
  return pecas;
}

async function ler(pedido) {
  let corpo = "";
  for await (const pedaco of pedido) {
    corpo += pedaco;
  }
  try {
    return JSON.parse(corpo);
  } catch {
    return {};
  }
}

createServer(async (pedido, resposta) => {
  const mandar = (codigo, corpo, tipo = "application/json") => {
    resposta.writeHead(codigo, { "Content-Type": `${tipo}; charset=utf-8` });
    resposta.end(tipo === "application/json" ? JSON.stringify(corpo) : corpo);
  };
  switch (`${pedido.method} ${pedido.url}`) {
    case "GET /": return mandar(200, PAGINA, "text/html");
    case "GET /tela.js": return mandar(200, TELA, "text/javascript");
    case "GET /cartaz.svg": return mandar(200, CARTAZ, "image/svg+xml");
    case "GET /api/pecas": return mandar(200, vitrine());
    case "GET /api/recados": return mandar(200, recados);
    case "GET /api/reservas": return mandar(200, reservas);
    case "POST /api/recados": {
      const { texto } = await ler(pedido);
      if (typeof texto !== "string" || !texto.trim() || texto.length > 200) {
        return mandar(400, { aviso: "O recado tem de 1 a 200 letras." });
      }
      recados.push({ nome: "visitante", texto });
      return mandar(201, { aviso: "Recado deixado." });
    }
    case "POST /api/reservas": {
      const { nome, telefone, peca, preco } = await ler(pedido);
      const escolhida = PECAS.find((outra) => outra.numero === peca);
      if (typeof nome !== "string" || nome.trim().length < 2 || !escolhida) {
        return mandar(400, { aviso: "Confira o nome e a peça." });
      }
      if (reservas.some((outra) => outra.peca === peca)) {
        return mandar(409, { aviso: "Essa peça já tem dono." });
      }
      reservas.push({ peca, nome, telefone, preco: preco });
      return mandar(201, { aviso: `Reservado: ${escolhida.nome}, por R$ ${reservas.at(-1).preco}.` });
    }
    default: return mandar(404, { aviso: "Não existe." });
  }
}).listen(8096, "127.0.0.1", () => console.log("Bazar em http://127.0.0.1:8096"));
