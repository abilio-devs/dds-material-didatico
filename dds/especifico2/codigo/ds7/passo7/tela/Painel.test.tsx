import { render, screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { chamadosDeExemplo } from "./dados";
import Painel from "./Painel";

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
  render(<Painel atende={false} aoPerderSessao={() => {}} />);
  expect(screen.getByRole("status")).toHaveTextContent("Buscando os chamados");
  expect(await screen.findByText(/Sem internet/)).toBeVisible();
  expect(cartoes()).toHaveLength(3);
});

test("sem servidor, explica e deixa tentar de novo", async () => {
  servidor.mockRejectedValueOnce(new TypeError("Failed to fetch"));
  render(<Painel atende={false} aoPerderSessao={() => {}} />);
  expect(await screen.findByRole("alert")).toHaveTextContent("Não consegui falar com o servidor");
  responde(chamadosDeExemplo);
  await userEvent.click(screen.getByRole("button", { name: "Tentar de novo" }));
  expect(await screen.findByText(/Sem internet/)).toBeVisible();
});

test("manda o chamado em JSON e mostra o que a API devolveu", async () => {
  responde(chamadosDeExemplo);
  render(<Painel atende={false} aoPerderSessao={() => {}} />);
  await screen.findByRole("list");
  await preencher();
  responde({ ...chamadosDeExemplo[0], numero: 41, sala: "105", problema: "O projetor não liga" }, 201);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByText(/#41 O projetor não liga/)).toBeVisible();
  const [endereco, opcoes] = servidor.mock.calls[1];
  expect(endereco).toBe("/api/chamados");
  expect(JSON.parse(opcoes!.body as string)).toEqual({
    sala: "105", problema: "O projetor não liga", salaInteira: false, impede: true, codigo: expect.any(String),
  });
  expect(screen.getByLabelText("Sala")).toHaveValue("");
});

test("se o envio falha, o que foi escrito continua lá", async () => {
  responde(chamadosDeExemplo);
  render(<Painel atende={false} aoPerderSessao={() => {}} />);
  await screen.findByRole("list");
  await preencher();
  responde({ status: 503 }, 503);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("não será aberto duas vezes");
  expect(screen.getByLabelText("Sala")).toHaveValue("105");
  expect(screen.getByRole("button", { name: "Abrir chamado" })).toBeEnabled();
});

test("enquanto espera, o botão não aceita outro clique", async () => {
  responde(chamadosDeExemplo);
  render(<Painel atende={false} aoPerderSessao={() => {}} />);
  await screen.findByRole("list");
  await preencher();
  servidor.mockReturnValueOnce(new Promise(() => {}));
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(screen.getByRole("button", { name: "Abrindo…" })).toBeDisabled();
  await userEvent.click(screen.getByRole("button", { name: "Abrindo…" }));
  expect(servidor).toHaveBeenCalledTimes(2);
});

test("repetir o envio manda o mesmo código; o chamado seguinte, outro", async () => {
  responde(chamadosDeExemplo);
  render(<Painel atende={false} aoPerderSessao={() => {}} />);
  await screen.findByRole("list");
  await preencher();
  const apertar = () => userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  servidor.mockRejectedValueOnce(new TypeError("Failed to fetch"));
  await apertar();
  responde({ ...chamadosDeExemplo[0], numero: 41 }, 201);
  await apertar();
  await preencher();
  responde({ ...chamadosDeExemplo[0], numero: 42 }, 201);
  await apertar();
  const codigos = servidor.mock.calls.slice(1).map(([, opcoes]) => JSON.parse(opcoes!.body as string).codigo);
  expect(codigos[1]).toBe(codigos[0]);
  expect(codigos[2]).not.toBe(codigos[0]);
});

test("quem atende assume, e o cartão muda", async () => {
  responde(chamadosDeExemplo);
  render(<Painel atende aoPerderSessao={() => {}} />);
  responde({ ...chamadosDeExemplo[0], situacao: "EM_ATENDIMENTO", atendidoPor: "Carla" });
  await userEvent.click(await screen.findByRole("button", { name: "Assumir o #1" }));
  expect(await screen.findByText("Com Carla")).toBeVisible();
  expect(servidor.mock.calls[1][0]).toBe("/api/chamados/1/assumir");
});

test("se alguém assumiu antes, explica e busca a fila de verdade", async () => {
  responde(chamadosDeExemplo);
  render(<Painel atende aoPerderSessao={() => {}} />);
  responde({ status: 409, detail: "Este chamado não está mais esperando." }, 409);
  responde([{ ...chamadosDeExemplo[0], situacao: "EM_ATENDIMENTO", atendidoPor: "Dani" }]);
  await userEvent.click(await screen.findByRole("button", { name: "Assumir o #1" }));
  expect(await screen.findByText("Com Dani")).toBeVisible();
  expect(screen.getByRole("alert")).toHaveTextContent("Chamado 1: Este chamado não está mais esperando.");
});

// Falta um teste, e é seu: quando a API recusa um campo, o motivo aparece embaixo dele.
