const HOJE = 2027;
const LIMITE = 3;
const VALIDADE = 2;
const sementes = [
  { nome: "Tomate", colheita: 2026, pacotes: 5 },
  { nome: "Alface", colheita: 2025, pacotes: 4 },
  { nome: "Cenoura", colheita: 2024, pacotes: 6 },
  { nome: "Rúcula", colheita: 2027, pacotes: 1 }
];
let levou = 0;
const lista = document.querySelector("#lista");
const busca = document.querySelector("#busca");
const aviso = document.querySelector("#aviso");

function motivoParaNaoLevar(semente) {
  if (levou > LIMITE) {
    return "Erro 3";
  }
  if (HOJE - semente.colheita >= VALIDADE) {
    return "Erro 7";
  }
  return "";
}

function levar(semente) {
  const motivo = motivoParaNaoLevar(semente);
  aviso.textContent = motivo;
  if (motivo === "") {
    semente.pacotes--;
    levou++;
  }
  desenhar();
}

function montar(semente) {
  const item = document.createElement("li");
  const nome = document.createElement("span");
  nome.textContent = `${semente.nome}, colheita de ${semente.colheita}: ${semente.pacotes} pacotes`;
  const botao = document.createElement("button");
  botao.textContent = `Levar ${semente.nome}`;
  botao.addEventListener("click", () => levar(semente));
  item.append(nome, botao);
  return item;
}

function desenhar() {
  const visiveis = sementes.filter((semente) => semente.nome.includes(busca.value));
  lista.replaceChildren(...visiveis.map(montar));
  document.querySelector("#levou").textContent = levou;
}

busca.addEventListener("input", desenhar);
desenhar();
