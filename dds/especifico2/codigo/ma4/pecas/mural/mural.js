// O mural de avisos da escola. Uso: node mural.js --sala=7
const { addDays, format } = require("date-fns");
const minimist = require("minimist");

const AVISOS = [
  { sala: 7, texto: "Projetor em conserto", desde: new Date(2027, 9, 28), dias: 5 },
  { sala: 3, texto: "Teclado novo", desde: new Date(2027, 9, 18), dias: 1 },
];

function linha(aviso) {
  return `${aviso.texto} (até ${format(addDays(aviso.desde, aviso.dias), "DD/MM/YYYY")})`;
}

function mural(argumentos) {
  const { sala } = minimist(argumentos);
  return AVISOS.filter((aviso) => sala === undefined || aviso.sala === sala).map(linha);
}

if (require.main === module) console.log(mural(process.argv.slice(2)).join("\n"));

module.exports = { mural };
