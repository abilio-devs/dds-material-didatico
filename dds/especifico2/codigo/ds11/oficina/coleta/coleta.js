async function mostrar() {
  const resposta = await fetch("rotas.json");
  const { atualizadoEm, rotas } = await resposta.json();
  document.querySelector("#aviso").textContent = `Atualizado em ${atualizadoEm}.`;
  document.querySelector("#rotas").replaceChildren(...rotas.map(({ bairro, dia, hora }) => {
    const item = document.createElement("li");
    item.textContent = `${bairro}: ${dia}, a partir das ${hora}`;
    return item;
  }));
}

mostrar();
