import { chamadosDeExemplo } from "./dados";
import { conferir, filtrar, ordenar } from "./regras";

test("filtrar não liga para maiúsculas nem espaços", () => {
  expect(filtrar(chamadosDeExemplo, "  LAB 2 ")).toHaveLength(2);
});

test("ordenar não muda a lista original", () => {
  const antes = [...chamadosDeExemplo];
  expect(ordenar(chamadosDeExemplo)[0].numero).toBe(2);
  expect(chamadosDeExemplo).toEqual(antes);
});

test("resposta não é resposta esquecida", () => {
  const erros = conferir({ sala: "105", problema: "O mouse falha", salaInteira: false, impede: null });
  expect(erros).toEqual({ impede: "Diga se impede alguém de trabalhar" });
});
