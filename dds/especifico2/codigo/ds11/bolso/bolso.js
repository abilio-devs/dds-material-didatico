// Uma lista de conferência que funciona no bolso. Não guarda nome de ninguém.
const PASSOS = [
  "O equipamento está ligado na tomada?",
  "O cabo de rede está firme nas duas pontas?",
  "Outra tomada ou outro cabo resolve?",
  "O defeito acontece com outra pessoa?",
  "Anotei a mensagem de erro, palavra por palavra?",
];

const lista = document.querySelector("#passos");
const marcados = new Set(JSON.parse(localStorage.getItem("bolso") ?? "[]"));

function desenhar() {
  lista.replaceChildren(...PASSOS.map((passo, posicao) => {
    const caixa = document.createElement("input");
    caixa.type = "checkbox";
    caixa.checked = marcados.has(posicao);
    caixa.addEventListener("change", () => {
      if (caixa.checked) {
        marcados.add(posicao);
      } else {
        marcados.delete(posicao);
      }
      localStorage.setItem("bolso", JSON.stringify([...marcados]));
    });
    const rotulo = document.createElement("label");
    rotulo.append(caixa, passo);
    const item = document.createElement("li");
    item.append(rotulo);
    return item;
  }));
}

document.querySelector("#limpar").addEventListener("click", () => {
  marcados.clear();
  localStorage.removeItem("bolso");
  desenhar();
});

desenhar();

// Falta ligar o ajudante, o sw.js, e escrever em #ajudante: "Pronto para funcionar sem internet."
