// Vistoria da rádio. Ligue o radio.mjs em outro terminal e rode: node vistoria.mjs
import { readFileSync } from "node:fs";

const RADIO = "http://127.0.0.1:8070";
const SENHA = "forró no sábado";

async function pedir(metodo, caminho, corpo, cookie = "") {
  const resposta = await fetch(RADIO + caminho, {
    method: metodo,
    headers: { "Content-Type": "application/json", cookie },
    body: corpo && JSON.stringify(corpo),
  });
  return { codigo: resposta.status, texto: await resposta.text(), cookie: resposta.headers.getSetCookie()[0] ?? "" };
}

const entrar = (usuario, senha) => pedir("POST", "/entrar", { usuario, senha });
const soOPar = (cookie) => cookie.split(";")[0];

const itens = {
  "entrar e mandar recado continua funcionando": async () => {
    const { cookie } = await entrar("duda", SENHA);
    const recado = await pedir("POST", "/recados", { texto: "Tem ensaio hoje" }, soOPar(cookie));
    return recado.codigo === 201 && recado.texto.includes("Duda");
  },
  "a senha não está escrita no programa": async () => {
    const programa = readFileSync(new URL("radio.mjs", import.meta.url), "utf8");
    return !programa.includes(SENHA) && !programa.includes("samba no domingo");
  },
  "a recusa não conta quem tem conta": async () => {
    const errou = await entrar("duda", "chute");
    const naoExiste = await entrar("zeca", "chute");
    return errou.codigo === 401 && naoExiste.codigo === 401 && errou.texto === naoExiste.texto;
  },
  "o código da sessão não se adivinha": async () => {
    const codigo = soOPar((await entrar("duda", SENHA)).cookie).split("=")[1] ?? "";
    return codigo.length >= 32;
  },
  "o cookie não é lido pela página": async () => /httponly/i.test((await entrar("duda", SENHA)).cookie),
  "a API não devolve a senha": async () => {
    const { cookie } = await entrar("duda", SENHA);
    const eu = await pedir("GET", "/eu", undefined, soOPar(cookie));
    return eu.codigo === 200 && eu.texto.includes("Duda") && !/senha|sal|embaralhad/i.test(eu.texto);
  },
  "sair encerra a sessão no servidor": async () => {
    const cookie = soOPar((await entrar("duda", SENHA)).cookie);
    await pedir("POST", "/sair", {}, cookie);
    return (await pedir("GET", "/eu", undefined, cookie)).codigo === 401;
  },
  "ninguém assina com o nome de outro": async () => {
    const { cookie } = await entrar("duda", SENHA);
    const recado = await pedir("POST", "/recados", { de: "Nico", texto: "Oi" }, soOPar(cookie));
    return !recado.texto.includes("Nico");
  },
};

let certos = 0;
for (const [item, conferir] of Object.entries(itens)) {
  let passou = false;
  try {
    passou = await conferir();
  } catch (erro) {
    if (erro.cause?.code === "ECONNREFUSED") {
      console.error("A rádio está desligada. Rode node radio.mjs em outro terminal.");
      process.exit(2);
    }
  }
  certos += passou;
  console.log(`${passou ? "OK   " : "FALTA"} ${item}`);
}
console.log(`${certos} de ${Object.keys(itens).length}`);
