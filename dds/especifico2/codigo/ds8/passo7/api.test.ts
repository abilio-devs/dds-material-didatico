import { FalhaDaApi, listarChamados } from "./api";
import { chamadosDeExemplo } from "./dados";

function respondeCom(codigo: number, corpo: unknown = {}) {
  vi.stubGlobal("fetch", vi.fn(async () => Response.json(corpo, { status: codigo })));
}

test("400 é culpa dos dados, e nada foi gravado", async () => {
  respondeCom(400);
  await expect(listarChamados()).rejects.toMatchObject({ incerta: false });
});

test("500 é culpa do servidor, e não dá para saber", async () => {
  respondeCom(500);
  await expect(listarChamados()).rejects.toThrow(FalhaDaApi);
  await expect(listarChamados()).rejects.toMatchObject({ incerta: true });
});

test("campo a mais não atrapalha", async () => {
  respondeCom(200, [{ ...chamadosDeExemplo[0], cor: "azul" }]);
  await expect(listarChamados()).resolves.toEqual([chamadosDeExemplo[0]]);
});

// Falta um teste, e é seu: uma resposta fora do contrato é recusada na porta.
