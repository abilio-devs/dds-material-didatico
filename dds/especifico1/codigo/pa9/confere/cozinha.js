const HOJE = "2027-06-10";
const doacoes = [
  { alimento: "Arroz", quilos: 5, validade: "2027-11-30" },
  { alimento: "Iogurte", quilos: 2, validade: "2027-06-13" },
  { alimento: "Pão", quilos: 1.5, validade: "2027-06-09" },
  { alimento: "Arroz", quilos: 10, validade: "2027-08-01" }
];
const boa = { alimento: "Feijão", quilos: "2", validade: "2027-07-01" };
conferir("diasAte: três dias", () => diasAte("2027-06-13", HOJE), 3);
conferir("diasAte: hoje é zero", () => diasAte("2027-06-10", HOJE), 0);
conferir("diasAte: vencido fica negativo", () => diasAte("2027-06-09", HOJE), -1);
conferir("situacao: vencido, usar logo e no prazo", () => ["2027-06-09", "2027-06-10", "2027-06-13", "2027-06-14"].map((dia) => situacao(dia, HOJE)), ["vencido", "usar logo", "usar logo", "no prazo"]);
conferir("porValidade: o que vence antes vem primeiro", () => porValidade(doacoes).map((d) => d.validade), ["2027-06-09", "2027-06-13", "2027-08-01", "2027-11-30"]);
conferir("porValidade: a lista original não muda", () => { porValidade(doacoes); return doacoes[0].validade; }, "2027-11-30");
conferir("quilosDe: soma os números", () => quilosDe(doacoes, "Arroz"), 15);
conferir("conferirDoacao: tudo certo", () => Object.keys(conferirDoacao(boa, HOJE)), []);
conferir("conferirDoacao: quilos em branco", () => Object.keys(conferirDoacao({ ...boa, quilos: "" }, HOJE)), ["quilos"]);
conferir("conferirDoacao: menos de meio quilo", () => Object.keys(conferirDoacao({ ...boa, quilos: "0.4" }, HOJE)), ["quilos"]);
conferir("conferirDoacao: alimento já vencido", () => Object.keys(conferirDoacao({ ...boa, validade: "2027-06-09" }, HOJE)), ["validade"]);
conferir("conferirDoacao: vence hoje, aceita", () => Object.keys(conferirDoacao({ ...boa, validade: "2027-06-10" }, HOJE)), []);
