import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter, useLocation } from "react-router";
import Trilhas from "./Trilhas";

function Endereco() {
  const { pathname, search } = useLocation();
  return <output>{decodeURIComponent(pathname + search)}</output>;
}

function abrirEm(endereco: string) {
  render(<MemoryRouter initialEntries={[endereco]}><Trilhas /><Endereco /></MemoryRouter>);
}

test("da lista para a trilha", async () => {
  abrirEm("/");
  await userEvent.click(screen.getByRole("link", { name: "Cachoeira" }));
  expect(screen.getByRole("heading", { name: "Cachoeira" })).toBeVisible();
});

test("um link com o nível já chega filtrado", () => {
  abrirEm("/?nivel=difícil");
  expect(screen.getAllByRole("listitem")).toHaveLength(1);
});

test("a próxima trilha é mesmo outra", async () => {
  abrirEm("/trilhas/1");
  await userEvent.click(screen.getByRole("link", { name: "Próxima trilha" }));
  expect(screen.getByRole("heading", { name: "Cachoeira" })).toBeVisible();
});

test("trilha que não existe é explicada", () => {
  abrirEm("/trilhas/99");
  expect(screen.getByText(/não existe/)).toBeVisible();
});

test("o nível escolhido vai para o endereço, e dá para mandar o link", async () => {
  abrirEm("/");
  await userEvent.selectOptions(screen.getByLabelText("Nível"), "fácil");
  expect(screen.getByRole("status")).toHaveTextContent("/?nivel=fácil");
  expect(screen.getAllByRole("listitem")).toHaveLength(2);
});
