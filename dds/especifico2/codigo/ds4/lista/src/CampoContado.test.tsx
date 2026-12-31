import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import CampoContado from "./CampoContado";

test("liga o rótulo ao campo", () => {
  render(<CampoContado rotulo="Recado" limite={10} />);
  expect(screen.getByLabelText("Recado")).toHaveValue("");
});

test("começa mostrando o limite inteiro", () => {
  render(<CampoContado rotulo="Recado" limite={10} />);
  expect(screen.getByRole("status")).toHaveTextContent("Faltam 10 letras");
});

test("conta enquanto a pessoa digita", async () => {
  render(<CampoContado rotulo="Recado" limite={10} />);
  await userEvent.type(screen.getByLabelText("Recado"), "oi Ana");
  expect(screen.getByRole("status")).toHaveTextContent("Faltam 4 letras");
});

test("no limite exato, ainda está certo", async () => {
  render(<CampoContado rotulo="Recado" limite={3} />);
  await userEvent.type(screen.getByLabelText("Recado"), "sol");
  expect(screen.getByRole("status")).toHaveTextContent("Faltam 0 letras");
  expect(screen.getByLabelText("Recado")).not.toBeInvalid();
});

test("passou do limite: avisa e marca o campo", async () => {
  render(<CampoContado rotulo="Recado" limite={3} />);
  await userEvent.type(screen.getByLabelText("Recado"), "solar");
  expect(screen.getByRole("status")).toHaveTextContent("Passou 2 letras");
  expect(screen.getByLabelText("Recado")).toBeInvalid();
});

test("dois campos na mesma tela não se misturam", async () => {
  render(<><CampoContado rotulo="Nome" limite={5} /><CampoContado rotulo="Bairro" limite={8} /></>);
  await userEvent.type(screen.getByLabelText("Nome"), "Rui");
  expect(screen.getByLabelText("Bairro")).toHaveValue("");
  expect(screen.getAllByRole("status")[1]).toHaveTextContent("Faltam 8 letras");
});
