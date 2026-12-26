// O conferidor: chama as suas funções e compara com o esperado.
const alvo = new URLSearchParams(location.search).get("alvo") ?? "regras";
const ONDE = { regras: "web/regras.js", cozinha: "oficina/cozinha.js" };
const arquivo = ONDE[alvo] ?? `lista/${alvo}.js`;
const saida = document.querySelector("#saida");
let certos = 0;
let total = 0;

function linha(texto, certo) {
  const item = document.createElement("li");
  item.textContent = (certo ? "ok: " : "FALTA: ") + texto;
  item.className = certo ? "" : "falta";
  saida.append(item);
}

function conferir(nome, acao, esperado) {
  total++;
  let motivo = "";
  try {
    const veio = JSON.stringify(acao());
    if (veio !== JSON.stringify(esperado)) {
      motivo = `esperava ${JSON.stringify(esperado)} e veio ${veio}`;
    }
  } catch (erro) {
    motivo = erro.message;
  }
  certos += motivo === "" ? 1 : 0;
  linha(motivo === "" ? nome : `${nome}: ${motivo}`, motivo === "");
}

function carregar(caminho) {
  return new Promise((pronto, falhou) => {
    const script = document.createElement("script");
    script.src = caminho;
    script.onload = pronto;
    script.onerror = () => falhou(new Error(`não achei o arquivo ${caminho}`));
    document.head.append(script);
  });
}

let quebrou = false;
window.addEventListener("error", () => { quebrou = true; });

async function rodar() {
  document.querySelector("#arquivo").textContent = arquivo;
  try {
    await carregar(arquivo);
    if (quebrou) {
      linha("o arquivo tem um erro que impede de ler. Aperte F12 e veja a linha no Console", false);
    }
    await carregar(`confere/${alvo}.js`);
  } catch (erro) {
    linha(erro.message, false);
  }
  document.querySelector("#total").textContent = `${certos} de ${total}`;
}

rodar();
