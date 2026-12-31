// Quantas horas faltam para o prazo de um chamado, com 1 hora de tolerância.
type Chamado = { sala: string; horas: number };

function restam(chamado: Chamado, passadas: number): number {
  return chamado.horas + 1 - passadas;
}

const doFormulario: Chamado = { sala: "Lab 2", horas: "24" };
console.log(`${doFormulario.sala}: restam ${restam(doFormulario, 1)} horas`);
