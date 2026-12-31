// O Help Desk 2.0 de treino: a tela e uma API de mentira, juntas, na porta 8094. Guarda tudo na memória.
// Uso: node ligar.mjs certa      (ou bonita, ou nova)
// Contas inventadas: ana, bruno e davi / bolo de milho quente     carla / chuva fina no telhado
import { randomBytes, randomUUID, scryptSync, timingSafeEqual } from "node:crypto";
import { readFile } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, join } from "node:path";

const HORAS = { alta: 2, média: 24, baixa: 120 };
const chamados = [];
const codigos = new Map();
const historico = new Map();
const sessoes = new Map();
const contas = new Map([
  ["ana", { nome: "Ana", papel: "SOLICITANTE", ...embaralhar("bolo de milho quente") }],
  ["bruno", { nome: "Bruno", papel: "SOLICITANTE", ...embaralhar("bolo de milho quente") }],
  ["davi", { nome: "Davi", papel: "COORDENACAO", ...embaralhar("bolo de milho quente") }],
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

function abrir({ sala, problema, salaInteira, impede, codigo }, abertoPor) {
  const repetido = codigo && chamados.find((um) => codigos.get(um.numero) === codigo && um.abertoPor === abertoPor);
  if (repetido) {
    return repetido;
  }
  const prioridade = salaInteira ? "alta" : impede ? "média" : "baixa";
  const agora = new Date();
  const vence = new Date(agora.getTime() + HORAS[prioridade] * 3_600_000);
  const chamado = {
    numero: chamados.length + 1, sala, problema, prioridade, situacao: "ABERTO",
    abertoEm: texto(agora), venceEm: texto(vence), atrasado: false, abertoPor, atendidoPor: null,
  };
  chamados.push(chamado);
  codigos.set(chamado.numero, codigo);
  historico.set(chamado.numero, [{ acao: "ABERTO", quando: texto(agora) }]);
  return chamado;
}

/** Data e hora no fuso deste computador, sem frações: 2027-09-06T08:30:00. */
function texto(data) {
  return new Date(data.getTime() - data.getTimezoneOffset() * 60_000).toISOString().slice(0, 19);
}

/** O motivo de cada campo recusado. */
function motivos(novo) {
  const campos = {};
  if (!novo.sala?.trim()) {
    campos.sala = "Escreva a sala, como Lab 2 ou 105";
  } else if (novo.sala.length > 40) {
    campos.sala = "A sala tem até 40 letras";
  }
  if (!novo.problema?.trim() || novo.problema.length < 5 || novo.problema.length > 300) {
    campos.problema = "Conte o que aconteceu, com 5 a 300 letras";
  }
  if (typeof novo.salaInteira !== "boolean") {
    campos.salaInteira = "Diga se afeta a sala inteira";
  }
  if (typeof novo.impede !== "boolean") {
    campos.impede = "Diga se impede alguém de trabalhar";
  }
  return campos;
}

/** Assume ou resolve. Devolve o código da resposta e o corpo. */
function mudar(numero, acao, nome) {
  const chamado = chamados.find((um) => um.numero === numero);
  if (!chamado) {
    return [404, { status: 404, detail: `O chamado ${numero} não existe.` }];
  }
  const [de, para, motivo] = acao === "assumir"
    ? ["ABERTO", "EM_ATENDIMENTO", "Este chamado não está mais esperando."]
    : ["EM_ATENDIMENTO", "RESOLVIDO", "Só dá para resolver um chamado que alguém assumiu."];
  if (chamado.situacao !== de) {
    return [409, { status: 409, detail: motivo }];
  }
  chamado.situacao = para;
  historico.get(numero).push({ acao: acao === "assumir" ? "ASSUMIDO" : "RESOLVIDO", quando: texto(new Date()) });
  if (acao === "assumir") {
    chamado.atendidoPor = nome;
  }
  return [200, chamado];
}

/** O que esta pessoa pode ver. O nome de quem abriu não aparece para a coordenação. */
function visiveis({ nome, papel }) {
  switch (papel) {
    case "TECNICO":
      return chamados;
    case "COORDENACAO":
      return chamados.map((um) => ({ ...um, abertoPor: null }));
    default:
      return chamados.filter((um) => um.abertoPor === nome);
  }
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

const versao = process.argv[2];
if (!["certa", "bonita", "nova"].includes(versao)) {
  console.error("Diga a versão: node ligar.mjs certa   (ou bonita, ou nova)");
  process.exit(2);
}
const TIPOS = { ".js": "text/javascript", ".css": "text/css" };

/** Entrega os arquivos da tela. Qualquer outro endereço recebe a página, e o React escolhe o que mostrar. */
async function entregar(caminho, resposta) {
  const arquivo = /^\/assets\/[\w-]+\.(js|css)$/.test(caminho) ? caminho : "/index.html";
  try {
    const corpo = await readFile(join(import.meta.dirname, versao, arquivo));
    resposta.writeHead(200, { "Content-Type": `${TIPOS[extname(arquivo)] ?? "text/html"}; charset=utf-8` });
    resposta.end(corpo);
  } catch {
    responder(resposta, 404, { status: 404 });
  }
}

const servidor = createServer(async (pedido, resposta) => {
  if (!pedido.url.startsWith("/api/")) {
    return entregar(pedido.url.split("?")[0], resposta);
  }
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
  const mudanca = pedido.url.match(/^\/api\/chamados\/(\d+)\/(assumir|resolver)$/);
  if (pedido.method === "POST" && mudanca) {
    if (papel !== "TECNICO") {
      return responder(resposta, 403, { status: 403 });
    }
    return responder(resposta, ...mudar(Number(mudanca[1]), mudanca[2], nome));
  }
  const um = pedido.url.match(/^\/api\/chamados\/(\d+)(\/historico)?$/);
  if (pedido.method === "GET" && um) {
    const chamado = visiveis({ nome, papel }).find((outro) => outro.numero === Number(um[1]));
    return chamado
      ? responder(resposta, 200, um[2] ? historico.get(chamado.numero) : chamado)
      : responder(resposta, 404, { status: 404, detail: `O chamado ${um[1]} não existe.` });
  }
  switch (`${pedido.method} ${pedido.url}`) {
    case "POST /api/sair":
      sessoes.delete(trazidos.JSESSIONID);
      return responder(resposta, 204);
    case "GET /api/eu":
      return responder(resposta, 200, { usuario, nome, papel });
    case "GET /api/chamados":
      return responder(resposta, 200, visiveis({ nome, papel }));
    case "POST /api/chamados":
      try {
        const novo = JSON.parse(corpo);
        const campos = motivos(novo);
        if (Object.keys(campos).length > 0) {
          return responder(resposta, 400, { status: 400, detail: "Confira os campos marcados.", campos });
        }
        return responder(resposta, 201, abrir(novo, nome));
      } catch {
        return responder(resposta, 400, { status: 400 });
      }
    default:
      return responder(resposta, 404, { status: 404 });
  }
});

abrir({ sala: "Lab 2", problema: "Sem internet em todos os computadores", salaInteira: true, impede: true }, "Bruno");
abrir({ sala: "Biblioteca", problema: "A impressora puxa duas folhas", salaInteira: false, impede: false }, "Ana");
servidor.listen(8094, "127.0.0.1", () => console.log(`Versão ${versao} em http://127.0.0.1:8094`));
