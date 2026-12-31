import { chamadosDeExemplo } from "./dados";
import { esquemaChamado } from "./esquemas";

// A tela e a API são publicadas em horas diferentes. Cada uma precisa aguentar a versão vizinha da outra.
const daApi20 = chamadosDeExemplo[0];
const daApi21 = { ...chamadosDeExemplo[0], abertoPor: null, aparelho: "Sensor do Lab 2" };

test("a tela nova entende a API que ainda não manda o aparelho", () => {
  expect(esquemaChamado.safeParse(daApi20).success).toBe(true);
});

test("a tela nova mostra quem avisou", () => {
  expect(esquemaChamado.parse(daApi21).aparelho).toBe("Sensor do Lab 2");
});

test("um campo que a tela não conhece é ignorado, e não derruba a página", () => {
  expect(esquemaChamado.parse({ ...daApi21, bateria: 71 })).not.toHaveProperty("bateria");
});

test("um campo que mudou de nome é percebido", () => {
  const { sala, ...resto } = daApi21;
  expect(esquemaChamado.safeParse({ ...resto, ambiente: sala }).success).toBe(false);
});
