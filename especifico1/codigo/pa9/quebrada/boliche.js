const formulario = document.querySelector("#jogada");
const placar = document.querySelector("placar");
const equipe = document.querySelector("#equipe");
const total = 0;

formulario.addEventListener("submit", () => {
  const nome = formulario.elements.nome.value;
  const primeira = formulario.elements.primeira.value;
  const segunda = formulario.elements.segunda.value;
  const pinos = primeira + segunda;

  const item = document.createElement("li");
  item.innerHTML = nome + ": " + pinos + " pinos";
  if (primeira === 10) {
    item.innerHTML += " STRIKE!";
  }
  placar.append(item);

  total += pinos;
  equipe.textContent = total;
});
