import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import { ANA, CARLA, chamadosDeExemplo, DAVI, HISTORIA } from "./dados";
import type { Eu } from "./esquemas";
import Rotas from "./Rotas";
import { ContextoDaSessao } from "./sessao";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  // A história tem a própria resposta, para não entrar na fila das outras.
  vi.stubGlobal("fetch", (endereco: string, opcoes: RequestInit) =>
    endereco.endsWith("/historico") ? Promise.resolve(Response.json(HISTORIA)) : servidor(endereco, opcoes));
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
  await userEvent.click(screen.getByRole("link", { name: "Voltar para a lista" }));
  expect(await screen.findAllByRole("listitem")).toHaveLength(3);
});

test("a busca vem do endereço", async () => {
  responde(chamadosDeExemplo);
  abrirEm("/?busca=lab");
  expect(await screen.findAllByRole("listitem")).toHaveLength(1);
  expect(screen.getByLabelText("Buscar por sala ou problema")).toHaveValue("lab");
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

test("só a equipe técnica tem o botão de assumir", async () => {
  responde(chamadosDeExemplo[0]);
  abrirEm("/chamados/1", ANA);
  await screen.findByText("Aberto por Ana");
  expect(screen.queryByRole("button")).not.toBeInTheDocument();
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

test("quem pede vê os seus, e quem atende vê a fila", async () => {
  responde([]);
  abrirEm("/", ANA);
  expect(await screen.findByRole("heading", { name: "Meus chamados" })).toBeVisible();
});

test("a coordenação acompanha, sem botão e sem o nome de quem pediu", async () => {
  responde({ ...chamadosDeExemplo[2], abertoPor: null });
  abrirEm("/chamados/3", DAVI);
  expect(await screen.findByText("Com Dani")).toBeVisible();
  expect(screen.queryByText(/Aberto por/)).not.toBeInTheDocument();
  expect(screen.queryByRole("button")).not.toBeInTheDocument();
});

test("o chamado conta a própria história, na ordem", async () => {
  responde(chamadosDeExemplo[2]);
  abrirEm("/chamados/3", ANA);
  const passos = await screen.findAllByRole("listitem");
  expect(passos.map((passo) => passo.textContent)).toEqual([
    "23/08, 10:00: Chamado aberto",
    "23/08, 10:32: A equipe técnica assumiu",
  ]);
});

test("a recusa por permissão vira uma frase", async () => {
  responde(chamadosDeExemplo[0]);
  abrirEm("/chamados/1", CARLA);
  servidor.mockResolvedValueOnce(new Response(null, { status: 403 }));
  responde(chamadosDeExemplo[0]);
  await userEvent.click(await screen.findByRole("button", { name: "Assumir" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("A sua conta não pode fazer isso.");
});

test.each(["/chamados/abc", "/chamados/0", "/nada"])("%s não existe, e a tela diz", async (endereco) => {
  abrirEm(endereco);
  expect(screen.getByRole("heading", { name: "Não achei esta página" })).toBeVisible();
  expect(servidor).not.toHaveBeenCalled();
});
