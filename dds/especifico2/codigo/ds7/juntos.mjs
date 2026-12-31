// Seis pedidos para assumir o mesmo chamado, no mesmo instante. Só um pode conseguir.
// Uso: node juntos.mjs NUMERO usuario "senha"       A API precisa estar ligada.
const [numero, usuario, senha] = process.argv.slice(2);
if (!senha) {
  console.error('Uso: node juntos.mjs NUMERO usuario "senha"');
  process.exit(2);
}

const API = "http://127.0.0.1:8080/api";
const cookies = new Map();

async function pedir(caminho, opcoes = {}) {
  const cookie = [...cookies].map(([nome, valor]) => `${nome}=${valor}`).join("; ");
  const resposta = await fetch(API + caminho, {
    ...opcoes, headers: { cookie, "X-XSRF-TOKEN": cookies.get("XSRF-TOKEN") ?? "" },
  });
  for (const novo of resposta.headers.getSetCookie()) {
    const [nome, valor] = novo.split(";")[0].split("=");
    cookies.set(nome, valor);
  }
  return resposta;
}

try {
  await pedir("/eu");
} catch {
  console.error("A API está desligada.");
  process.exit(1);
}
const entrada = await pedir("/entrar", { method: "POST", body: new URLSearchParams({ usuario, senha }) });
if (!entrada.ok) {
  console.error(`Não entrou: ${entrada.status}`);
  process.exit(1);
}

const pedidos = Array.from({ length: 6 }, () => pedir(`/chamados/${numero}/assumir`, { method: "POST" }));
for (const resposta of await Promise.all(pedidos)) {
  const corpo = await resposta.json();
  console.log(resposta.status, corpo.detail ?? `ficou com ${corpo.atendidoPor}`);
}
