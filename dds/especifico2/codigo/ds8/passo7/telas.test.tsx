import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import { ANA, CARLA, chamadosDeExemplo } from "./dados";
import type { Eu } from "./esquemas";
import Rotas from "./Rotas";
import { ContextoDaSessao } from "./sessao";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  vi.stubGlobal("fetch", servidor);
});

function responde(corpo: unknown, codigo = 200) {
  servidor.mockResolvedValueOnce(Response.json(corpo, { status: codigo }));
}

function abrirEm(endereco: string, eu: Eu = ANA) {
  render(
    <MemoryRouter initialEntries={[endereco]}>
      <ContextoDaSessao value={{ eu, entradas: 1, aoPerderSessao: () => {} }}><Rotas /></ContextoDaSessao>
    </MemoryRouter>,
  );
}

async function preencher() {
  await userEvent.type(screen.getByLabelText("Sala"), "105");
  await userEvent.type(screen.getByLabelText("O que aconteceu?"), "O projetor não liga");
  const sala = screen.getByRole("group", { name: "Afeta a sala inteira?" });
  const impede = screen.getByRole("group", { name: "Impede alguém de trabalhar?" });
  await userEvent.click(within(sala).getByLabelText("Não"));
  await userEvent.click(within(impede).getByLabelText("Sim"));
}

test("do cartão para o chamado, e de volta", async () => {
  responde(chamadosDeExemplo);
  abrirEm("/");
  responde(chamadosDeExemplo[1]);
  await userEvent.click(await screen.findByRole("link", { name: /Sem internet/ }));
  expect(await screen.findByText("Aberto por Bruno")).toBeVisible();
  expect(servidor.mock.calls[1][0]).toBe("/api/chamados/2");
  responde(chamadosDeExemplo);
  await userEvent.click(screen.getByRole("link", { name: "Voltar para a fila" }));
  expect(await screen.findAllByRole("listitem")).toHaveLength(3);
});

test("abrir leva à página do chamado novo", async () => {
  abrirEm("/novo");
  await preencher();
  responde({ ...chamadosDeExemplo[0], numero: 41 }, 201);
  responde({ ...chamadosDeExemplo[0], numero: 41 });
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByRole("heading", { name: "Chamado 41" })).toBeVisible();
});

test("a recusa da API aparece embaixo do campo, e nada se perde", async () => {
  abrirEm("/novo");
  await preencher();
  responde({ detail: "Confira os campos marcados.", campos: { sala: "A sala 105 foi fechada" } }, 400);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByText("A sala 105 foi fechada")).toBeVisible();
  expect(screen.getByLabelText("Sala")).toHaveValue("105");
});

test("se alguém assumiu antes, explica e mostra a situação de verdade", async () => {
  responde(chamadosDeExemplo[0]);
  abrirEm("/chamados/1", CARLA);
  responde({ detail: "Este chamado não está mais esperando." }, 409);
  responde({ ...chamadosDeExemplo[0], situacao: "EM_ATENDIMENTO", atendidoPor: "Dani" });
  await userEvent.click(await screen.findByRole("button", { name: "Assumir" }));
  expect(await screen.findByText("Com Dani")).toBeVisible();
  expect(screen.getByRole("alert")).toHaveTextContent("Este chamado não está mais esperando.");
});

test.each(["/chamados/abc", "/chamados/0", "/nada"])("%s não existe, e a tela diz", async (endereco) => {
  abrirEm(endereco);
  expect(screen.getByRole("heading", { name: "Não achei esta página" })).toBeVisible();
  expect(servidor).not.toHaveBeenCalled();
});

// Faltam dois testes, e são seus:
// 1. a busca vem do endereço;
// 2. só a equipe técnica tem o botão de assumir.
