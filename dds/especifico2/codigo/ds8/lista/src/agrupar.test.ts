import { agrupar } from "./agrupar";

const LIVROS = [
  { titulo: "Mapa", estante: "A" as const, paginas: 90 },
  { titulo: "Rio", estante: "B" as const, paginas: 210 },
  { titulo: "Ponte", estante: "A" as const, paginas: 40 },
];

test("junta pelo que a função disser", () => {
  const grupos = agrupar(LIVROS, (livro) => livro.estante);
  expect(grupos.A).toEqual([LIVROS[0], LIVROS[2]]);
  expect(grupos.B).toEqual([LIVROS[1]]);
});

test("serve para qualquer coisa, e não só para livros", () => {
  expect(agrupar([1, 2, 3, 4], (numero) => numero % 2 === 0 ? "par" : "ímpar"))
    .toEqual({ par: [2, 4], ímpar: [1, 3] });
});

test("não muda a lista recebida", () => {
  const copia = [...LIVROS];
  agrupar(LIVROS, (livro) => livro.estante);
  expect(LIVROS).toEqual(copia);
});

test("o tipo sabe quais grupos podem existir", () => {
  const grupos = agrupar(LIVROS, (livro) => livro.estante);
  expectTypeOf(grupos.A).toEqualTypeOf<(typeof LIVROS)[number][] | undefined>();
  // @ts-expect-error a estante C não existe, e o TypeScript precisa saber
  expect(grupos.C).toBeUndefined();
});
