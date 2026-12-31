import { tentar } from "./tentar";

const semEspera = async () => {};

test("deu certo na primeira: chama uma vez só", async () => {
  const tarefa = vi.fn(async () => "pronto");
  expect(await tentar(tarefa, 3, semEspera)).toBe("pronto");
  expect(tarefa).toHaveBeenCalledTimes(1);
});

test("falhou duas vezes e depois deu certo", async () => {
  const tarefa = vi.fn<() => Promise<number>>()
    .mockRejectedValueOnce(new Error("um")).mockRejectedValueOnce(new Error("dois")).mockResolvedValue(7);
  expect(await tentar(tarefa, 3, semEspera)).toBe(7);
  expect(tarefa).toHaveBeenCalledTimes(3);
});

test("acabaram as tentativas: devolve o último erro", async () => {
  const tarefa = vi.fn<() => Promise<number>>()
    .mockRejectedValueOnce(new Error("um")).mockRejectedValue(new Error("dois"));
  await expect(tentar(tarefa, 2, semEspera)).rejects.toThrow("dois");
  expect(tarefa).toHaveBeenCalledTimes(2);
});

test("espera cada vez mais entre as tentativas: 1, 2 e 4 segundos", async () => {
  const espera = vi.fn(semEspera);
  await expect(tentar(async () => { throw new Error("sempre"); }, 4, espera)).rejects.toThrow("sempre");
  expect(espera.mock.calls).toEqual([[1000], [2000], [4000]]);
});

test("com uma tentativa só, não espera", async () => {
  const espera = vi.fn(semEspera);
  await expect(tentar(async () => { throw new Error("não"); }, 1, espera)).rejects.toThrow("não");
  expect(espera).not.toHaveBeenCalled();
});
