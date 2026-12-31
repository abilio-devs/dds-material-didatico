import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import App from "./App";
import { chamadosDeExemplo } from "./dados";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  vi.stubGlobal("fetch", servidor);
});

function responde(corpo: unknown, codigo = 200) {
  servidor.mockResolvedValueOnce(Response.json(corpo, { status: codigo }));
}

function cartoes() {
  return within(screen.getByRole("list")).queryAllByRole("listitem");
}

async function preencher() {
  await userEvent.type(screen.getByLabelText("Sala"), "105");
  await userEvent.type(screen.getByLabelText("O que aconteceu?"), "O projetor não liga");
  const sala = screen.getByRole("group", { name: "Afeta a sala inteira?" });
  const impede = screen.getByRole("group", { name: "Impede alguém de trabalhar?" });
  await userEvent.click(within(sala).getByLabelText("Não"));
  await userEvent.click(within(impede).getByLabelText("Sim"));
}

test("diz que está buscando e depois mostra a fila", async () => {
  responde(chamadosDeExemplo);
  render(<App />);
  expect(screen.getByRole("status")).toHaveTextContent("Buscando os chamados");
  expect(await screen.findByText(/Sem internet/)).toBeVisible();
  expect(cartoes()).toHaveLength(3);
});

test("manda o chamado em JSON e mostra o que a API devolveu", async () => {
  responde(chamadosDeExemplo);
  render(<App />);
  await screen.findByRole("list");
  await preencher();
  responde({ ...chamadosDeExemplo[0], numero: 41, sala: "105", problema: "O projetor não liga" }, 201);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByText(/#41 O projetor não liga/)).toBeVisible();
  const [endereco, opcoes] = servidor.mock.calls[1];
  expect(endereco).toBe("/api/chamados");
  expect(JSON.parse(opcoes!.body as string)).toEqual(
    { sala: "105", problema: "O projetor não liga", salaInteira: false, impede: true });
  expect(screen.getByLabelText("Sala")).toHaveValue("");
});

test("se o envio falha, o que foi escrito continua lá", async () => {
  responde(chamadosDeExemplo);
  render(<App />);
  await screen.findByRole("list");
  await preencher();
  responde({ status: 503 }, 503);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("ele pode ter sido aberto");
  expect(screen.getByLabelText("Sala")).toHaveValue("105");
  expect(screen.getByRole("button", { name: "Abrir chamado" })).toBeEnabled();
});

// Faltam dois testes, e são seus:
// 1. sem servidor, a tela explica, e "Tentar de novo" traz a fila;
// 2. enquanto espera, o botão não aceita outro clique.
