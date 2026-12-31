// Uma API de mentira, com o contrato do DS6: agora ela pede conta. Guarda tudo na memória.
// Uso: node api-de-mentira.mjs          Serve para estudar em casa, sem Java e sem banco.
// Contas inventadas: ana / bolo de milho quente     carla / chuva fina no telhado
import { randomBytes, randomUUID, scryptSync, timingSafeEqual } from "node:crypto";
import { createServer } from "node:http";

const HORAS = { alta: 2, média: 24, baixa: 120 };
const chamados = [];
const sessoes = new Map();
const contas = new Map([
  ["ana", { nome: "Ana", papel: "SOLICITANTE", ...embaralhar("bolo de milho quente") }],
  ["carla", { nome: "Carla", papel: "TECNICO", ...embaralhar("chuva fina no telhado") }],
]);

function embaralhar(senha, sal = randomBytes(16)) {
  return { sal, embaralhado: scryptSync(senha, sal, 32) };
}

function confere(conta, senha) {
  return conta !== undefined && timingSafeEqual(embaralhar(senha, conta.sal).embaralhado, conta.embaralhado);
}

function cookies(pedido) {
  return Object.fromEntries((pedido.headers.cookie ?? "").split("; ").map((um) => um.split("=")));
}

function abrir({ sala, problema, salaInteira, impede }, abertoPor) {
  const prioridade = salaInteira ? "alta" : impede ? "média" : "baixa";
  const agora = new Date();
  const vence = new Date(agora.getTime() + HORAS[prioridade] * 3_600_000);
  const chamado = {
    numero: chamados.length + 1, sala, problema, prioridade, situacao: "ABERTO",
    abertoEm: texto(agora), venceEm: texto(vence), atrasado: false, abertoPor,
  };
  chamados.push(chamado);
  return chamado;
}

/** Data e hora no fuso deste computador, sem frações: 2027-09-06T08:30:00. */
function texto(data) {
  return new Date(data.getTime() - data.getTimezoneOffset() * 60_000).toISOString().slice(0, 19);
}

function aceito(novo) {
  return typeof novo?.sala === "string" && novo.sala.trim() !== "" && novo.sala.length <= 40
    && typeof novo.problema === "string" && novo.problema.trim().length >= 5 && novo.problema.length <= 300
    && typeof novo.salaInteira === "boolean" && typeof novo.impede === "boolean";
}

function responder(resposta, codigo, corpo) {
  resposta.writeHead(codigo, { "Content-Type": "application/json" });
  resposta.end(codigo === 204 ? undefined : JSON.stringify(corpo));
}

async function lerCorpo(pedido) {
  let corpo = "";
  for await (const pedaco of pedido) {
    corpo += pedaco;
  }
  return corpo;
}

const servidor = createServer(async (pedido, resposta) => {
  console.log(`${pedido.method} ${pedido.url}`);
  const trazidos = cookies(pedido);
  const usuario = sessoes.get(trazidos.JSESSIONID);
  const codigo = trazidos["XSRF-TOKEN"] || randomUUID();
  resposta.setHeader("Set-Cookie", `XSRF-TOKEN=${codigo}; Path=/`);
  if (pedido.method !== "GET" && pedido.headers["x-xsrf-token"] !== trazidos["XSRF-TOKEN"]) {
    return responder(resposta, 403, { status: 403 });
  }
  const corpo = await lerCorpo(pedido);

  if (pedido.method === "POST" && pedido.url === "/api/entrar") {
    const campos = new URLSearchParams(corpo);
    if (!confere(contas.get(campos.get("usuario")), campos.get("senha") ?? "")) {
      return responder(resposta, 401, { status: 401 });
    }
    const nova = randomUUID();
    sessoes.set(nova, campos.get("usuario"));
    resposta.appendHeader("Set-Cookie", `JSESSIONID=${nova}; Path=/; HttpOnly; SameSite=Lax`);
    return responder(resposta, 204);
  }
  if (!usuario) {
    return responder(resposta, 401, { status: 401 });
  }
  const { nome, papel } = contas.get(usuario);
  switch (`${pedido.method} ${pedido.url}`) {
    case "POST /api/sair":
      sessoes.delete(trazidos.JSESSIONID);
      return responder(resposta, 204);
    case "GET /api/eu":
      return responder(resposta, 200, { usuario, nome, papel });
    case "GET /api/chamados":
      return responder(resposta, 200, chamados);
    case "POST /api/chamados":
      try {
        const novo = JSON.parse(corpo);
        return aceito(novo) ? responder(resposta, 201, abrir(novo, nome)) : responder(resposta, 400, { status: 400 });
      } catch {
        return responder(resposta, 400, { status: 400 });
      }
    default:
      return responder(resposta, 404, { status: 404 });
  }
});

abrir({ sala: "Lab 2", problema: "Sem internet em todos os computadores", salaInteira: true, impede: true }, null);
abrir({ sala: "Biblioteca", problema: "A impressora puxa duas folhas", salaInteira: false, impede: false }, null);
servidor.listen(8080, "127.0.0.1", () => console.log("API de mentira em http://127.0.0.1:8080"));
