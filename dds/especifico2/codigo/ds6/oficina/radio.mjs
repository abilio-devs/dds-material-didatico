// O sistema da rádio do bairro. Contas e recados inventados, tudo na memória.
// Uso: node radio.mjs        Ele liga na porta 8070. A vistoria é: node vistoria.mjs
import { createServer } from "node:http";

const contas = [
  { usuario: "duda", nome: "Duda", senha: "forró no sábado" },
  { usuario: "nico", nome: "Nico", senha: "samba no domingo" },
];
const sessoes = new Map();
const recados = [];
let proxima = 1;

function sessaoDe(pedido) {
  const achado = (pedido.headers.cookie ?? "").match(/sessao=([^;]+)/);
  return achado?.[1];
}

function responder(resposta, codigo, corpo) {
  resposta.writeHead(codigo, { "Content-Type": "application/json" });
  resposta.end(JSON.stringify(corpo));
}

createServer(async (pedido, resposta) => {
  let texto = "";
  for await (const pedaco of pedido) {
    texto += pedaco;
  }
  const corpo = texto ? JSON.parse(texto) : {};
  const conta = sessoes.get(sessaoDe(pedido));

  switch (`${pedido.method} ${pedido.url}`) {
    case "POST /entrar": {
      const achada = contas.find((uma) => uma.usuario === corpo.usuario);
      if (!achada) {
        return responder(resposta, 401, { aviso: "Usuário não existe" });
      }
      if (achada.senha !== corpo.senha) {
        return responder(resposta, 401, { aviso: "Senha errada" });
      }
      const sessao = String(proxima);
      proxima += 1;
      sessoes.set(sessao, achada);
      resposta.setHeader("Set-Cookie", `sessao=${sessao}; Path=/`);
      return responder(resposta, 200, { aviso: "Bem-vindo" });
    }
    case "GET /eu":
      return conta ? responder(resposta, 200, conta) : responder(resposta, 401, {});
    case "POST /sair":
      resposta.setHeader("Set-Cookie", "sessao=; Path=/; Max-Age=0");
      return responder(resposta, 200, {});
    case "GET /recados":
      return responder(resposta, 200, recados);
    case "POST /recados":
      if (!conta) {
        return responder(resposta, 401, {});
      }
      recados.push({ de: corpo.de ?? conta.nome, texto: corpo.texto });
      return responder(resposta, 201, recados.at(-1));
    default:
      return responder(resposta, 404, {});
  }
}).listen(8070, "127.0.0.1", () => console.log("Rádio em http://127.0.0.1:8070"));
