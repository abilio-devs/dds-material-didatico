let extra = 0;

function preco(minutos) {
  if (minutos < 30) {
    return 0;
  }
  return Math.min(Math.round(minutos / 60) * 3, 15);
}

function campo(nome) {
  return document.querySelector("#" + nome);
}

campo("calcular").addEventListener("click", () => {
  const minutos = Number(campo("minutos").value);
  const idade = Number(campo("idade").value);
  if (idade < 12 && !campo("adulto").checked) {
    campo("resposta").textContent = "Precisa de um adulto junto.";
    return;
  }
  if (campo("capacete").checked) {
    extra = extra + 2;
  }
  campo("resposta").textContent = `R$ ${preco(minutos) + extra}`;
});

campo("limpar").addEventListener("click", () => {
  campo("minutos").value = "";
  campo("idade").value = "";
  campo("resposta").textContent = "";
});
