import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router";
import App from "./App";
import { ANA, CARLA, chamadosDeExemplo, HISTORIA } from "./dados";

const servidor = vi.fn<typeof fetch>();

beforeEach(() => {
  servidor.mockReset();
  // A história tem a própria resposta, para não entrar na fila das outras.
  vi.stubGlobal("fetch", (endereco: string, opcoes: RequestInit) =>
    endereco.endsWith("/historico") ? Promise.resolve(Response.json(HISTORIA)) : servidor(endereco, opcoes));
  document.cookie = "XSRF-TOKEN=abc123";
});

function responde(codigo: number, corpo?: unknown) {
  servidor.mockResolvedValueOnce(
    corpo === undefined ? new Response(null, { status: codigo }) : Response.json(corpo, { status: codigo }));
}

function ligar(endereco = "/") {
  render(<MemoryRouter initialEntries={[endereco]}><App /></MemoryRouter>);
}

async function preencherEEntrar(usuario: string, senha: string) {
  await userEvent.type(await screen.findByLabelText("Usuário"), usuario);
  await userEvent.type(screen.getByLabelText("Senha"), senha);
  await userEvent.click(screen.getByRole("button", { name: "Entrar" }));
}

test("quem não entrou vê a porta, e não a fila", async () => {
  responde(401);
  ligar();
  expect(await screen.findByRole("heading", { name: "Entrar" })).toBeVisible();
  expect(screen.queryByText(/chamados/i)).not.toBeInTheDocument();
});

test("quem entra vê o próprio nome e a fila", async () => {
  responde(401);
  ligar();
  await screen.findByLabelText("Usuário");
  responde(204);
  responde(200, CARLA);
  responde(200, chamadosDeExemplo);
  await preencherEEntrar("Carla", "chuva fina no telhado");
  expect(await screen.findByText(/Carla, equipe técnica/)).toBeVisible();
  expect(await screen.findByText(/Sem internet/)).toBeVisible();
  const opcoes = servidor.mock.calls[1][1]!;
  expect(String(opcoes.body)).toBe("usuario=carla&senha=chuva+fina+no+telhado");
  expect(opcoes.headers).toEqual({ "X-XSRF-TOKEN": "abc123" });
});

test("senha errada não diz qual dos dois errou, e limpa só a senha", async () => {
  responde(401);
  ligar();
  await screen.findByLabelText("Usuário");
  responde(401);
  await preencherEEntrar("ana", "qualquer coisa");
  expect(await screen.findByRole("alert")).toHaveTextContent("Usuário ou senha não conferem.");
  expect(screen.getByLabelText("Usuário")).toHaveValue("ana");
  expect(screen.getByLabelText("Senha")).toHaveValue("");
});

test("quem recebe um link entra e cai no chamado do link", async () => {
  responde(401);
  ligar("/chamados/2");
  await screen.findByLabelText("Usuário");
  responde(204);
  responde(200, ANA);
  responde(200, chamadosDeExemplo[1]);
  await preencherEEntrar("ana", "bolo de milho quente");
  expect(await screen.findByRole("heading", { name: "Chamado 2" })).toBeVisible();
  expect(await screen.findByText(/Sem internet/)).toBeVisible();
});

test("se a sessão acaba no meio, o que foi escrito volta depois de entrar", async () => {
  responde(200, ANA);
  ligar("/novo");
  await userEvent.type(await screen.findByLabelText("Sala"), "105");
  await userEvent.type(screen.getByLabelText("O que aconteceu?"), "O projetor não liga");
  for (const pergunta of screen.getAllByLabelText("Não")) {
    await userEvent.click(pergunta);
  }
  responde(401);
  await userEvent.click(screen.getByRole("button", { name: "Abrir chamado" }));
  expect(await screen.findByText(/A sua sessão acabou/)).toBeVisible();
  expect(screen.getByLabelText("Sala")).not.toBeVisible();
  responde(204);
  responde(200, ANA);
  await preencherEEntrar("ana", "bolo de milho quente");
  expect(await screen.findByText(/Ana, solicitante/)).toBeVisible();
  expect(screen.getByLabelText("Sala")).toHaveValue("105");
});
