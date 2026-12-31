import { FalhaDaApi, listarChamados } from "./api";

function respondeCom(codigo: number) {
  vi.stubGlobal("fetch", vi.fn(async () => Response.json({ status: codigo }, { status: codigo })));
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
