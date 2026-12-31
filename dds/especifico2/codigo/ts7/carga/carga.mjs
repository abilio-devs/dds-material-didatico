// Muita gente ao mesmo tempo, por dez segundos. Uso: node carga.mjs 300
// Outro endereço: ALVO=http://127.0.0.1:8080 node carga.mjs 50
import { resumir } from "./medidas.mjs";

const PESSOAS = Number(process.argv[2] ?? 10);
const SEGUNDOS = 10;
const ALVO = process.env.ALVO ?? "http://127.0.0.1:8095";
const USUARIO = "ana";
const SENHA = process.env.SENHA ?? "bolo de milho quente";   // conta inventada, só do treino

if (!["127.0.0.1", "localhost"].includes(new URL(ALVO).hostname)) {
  console.error("Teste de carga em sistema dos outros é ataque. Este programa só mede a sua própria máquina.");
  process.exit(2);
}
if (!Number.isInteger(PESSOAS) || PESSOAS < 1 || PESSOAS > 500) {
  console.error("Diga quantas pessoas, de 1 a 500: node carga.mjs 300");
  process.exit(2);
}

const biscoitos = (resposta) => resposta.headers.getSetCookie().map((um) => um.split(";")[0]);

async function entrar() {
  const primeira = await fetch(`${ALVO}/api/eu`);
  const codigo = biscoitos(primeira).find((um) => um.startsWith("XSRF-TOKEN="));
  const resposta = await fetch(`${ALVO}/api/entrar`, {
    method: "POST",
    headers: { Cookie: codigo, "X-XSRF-TOKEN": codigo.slice("XSRF-TOKEN=".length) },
    body: new URLSearchParams({ usuario: USUARIO, senha: SENHA }),
  });
  if (!resposta.ok) {
    throw new Error(`não consegui entrar: ${resposta.status}`);
  }
  return biscoitos(resposta).find((um) => um.startsWith("JSESSIONID="));
}

const pausa = (ms) => new Promise((seguir) => setTimeout(seguir, ms));
const pedidos = [];

async function pessoa(sessao, fim) {
  await pausa(Math.random() * 1000);                       // ninguém chega no mesmo milésimo
  while (Date.now() < fim) {
    const inicio = performance.now();
    let deuCerto = false;
    try {
      const resposta = await fetch(`${ALVO}/api/chamados`, { headers: { Cookie: sessao } });
      await resposta.arrayBuffer();
      deuCerto = resposta.ok;
    } catch {
      deuCerto = false;
    }
    pedidos.push({ tempo: performance.now() - inicio, deuCerto });
    await pausa(1000 + Math.random() * 2000);              // o tempo de ler a lista
  }
}

const sessao = await entrar();
const fim = Date.now() + SEGUNDOS * 1000;
await Promise.all(Array.from({ length: PESSOAS }, () => pessoa(sessao, fim)));

const resumo = resumir(pedidos);
const ms = (valor) => valor === null ? "sem dado" : `${Math.round(valor)} ms`;
console.log(`pessoas: ${PESSOAS} | pedidos: ${resumo.pedidos} | erros: ${resumo.erros}`);
console.log(`média: ${ms(resumo.media)} | metade até: ${ms(resumo.p50)} | 95% até: ${ms(resumo.p95)} | pior: ${ms(resumo.pior)}`);
