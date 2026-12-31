// Uma API de mentira, com o mesmo contrato do DS3. Guarda tudo na memória.
// Uso: node api-de-mentira.mjs          Serve para estudar em casa, sem Java e sem banco.
import { createServer } from "node:http";

const HORAS = { alta: 2, média: 24, baixa: 120 };
const chamados = [];

function abrir({ sala, problema, salaInteira, impede }) {
  const prioridade = salaInteira ? "alta" : impede ? "média" : "baixa";
  const agora = new Date();
  const vence = new Date(agora.getTime() + HORAS[prioridade] * 3_600_000);
  const chamado = {
    numero: chamados.length + 1, sala, problema, prioridade, situacao: "ABERTO",
    abertoEm: texto(agora), venceEm: texto(vence), atrasado: false,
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
  resposta.end(JSON.stringify(corpo));
}

const servidor = createServer(async (pedido, resposta) => {
  console.log(`${pedido.method} ${pedido.url}`);
  if (pedido.url !== "/api/chamados") {
    return responder(resposta, 404, { status: 404 });
  }
  if (pedido.method === "GET") {
    return responder(resposta, 200, chamados);
  }
  if (pedido.method !== "POST") {
    return responder(resposta, 405, { status: 405 });
  }
  let corpo = "";
  for await (const pedaco of pedido) {
    corpo += pedaco;
  }
  try {
    const novo = JSON.parse(corpo);
    return aceito(novo) ? responder(resposta, 201, abrir(novo)) : responder(resposta, 400, { status: 400 });
  } catch {
    return responder(resposta, 400, { status: 400 });
  }
});

abrir({ sala: "Lab 2", problema: "Sem internet em todos os computadores", salaInteira: true, impede: true });
abrir({ sala: "Biblioteca", problema: "A impressora puxa duas folhas", salaInteira: false, impede: false });
servidor.listen(8080, "127.0.0.1", () => console.log("API de mentira em http://127.0.0.1:8080"));
