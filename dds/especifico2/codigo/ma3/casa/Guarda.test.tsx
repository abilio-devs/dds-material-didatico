// O teste de guarda: o texto de quem pede conserto nunca vira pedaço da página.
import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router";
import Cartao from "./Cartao";
import { chamadosDeExemplo } from "./dados";

test.each([
  'A tecla "Enter" do computador 9 afunda',
  "O <b>mouse</b> & o teclado",
  '<img src="x" onerror="document.title=1">',
])("o cartão mostra o texto como foi escrito: %s", (problema) => {
  const { container } = render(
    <MemoryRouter><Cartao chamado={{ ...chamadosDeExemplo[0], problema }} /></MemoryRouter>);
  expect(screen.getByRole("link")).toHaveTextContent(problema);
  expect(container.querySelector("b, img")).toBeNull();
});
