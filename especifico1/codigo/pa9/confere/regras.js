const EXEMPLO = [
  { numero: 1, sala: "Lab 2", problema: "Sem internet", prioridade: "baixa", abertoEm: "2027-06-09T08:00", situacao: "ABERTO", tecnico: null },
  { numero: 2, sala: "Sala 105", problema: "Projetor", prioridade: "alta", abertoEm: "2027-06-09T08:00", situacao: "EM_ATENDIMENTO", tecnico: "Carla" },
  { numero: 3, sala: "Lab 2", problema: "Mouse quebrado", prioridade: "média", abertoEm: "2027-06-01T08:00", situacao: "RESOLVIDO", tecnico: "Carla" }
];
const numeros = (lista) => lista.map((chamado) => chamado.numero);
const certo = { sala: "105", problema: "o projetor não liga", salaInteira: "s", impede: "n" };

conferir("classificar: sala inteira é alta", () => classificar(true, false), "alta");
conferir("classificar: só impede é média", () => classificar(false, true), "média");
conferir("classificar: nenhum dos dois é baixa", () => classificar(false, false), "baixa");
conferir("emAberto: aberto, em atendimento e resolvido", () => EXEMPLO.map(emAberto), [true, true, false]);
conferir("vencimento: alta soma 2 horas", () => vencimento(EXEMPLO[1]).getHours(), 10);
conferir("vencimento: baixa soma 5 dias", () => vencimento(EXEMPLO[0]).getDate(), 14);
conferir("vencimento: não mexe no chamado", () => { vencimento(EXEMPLO[1]); return EXEMPLO[1].abertoEm; }, "2027-06-09T08:00");
conferir("atrasado: em ponto ainda não atrasou", () => atrasado(EXEMPLO[1], "2027-06-09T10:00"), false);
conferir("atrasado: um minuto depois, atrasou", () => atrasado(EXEMPLO[1], "2027-06-09T10:01"), true);
conferir("atrasado: resolvido nunca atrasa", () => atrasado(EXEMPLO[2], "2027-06-09T10:00"), false);
conferir("filtrar: pela sala, sem ligar para maiúsculas", () => numeros(filtrar(EXEMPLO, "lab")), [1, 3]);
conferir("filtrar: pelo problema, com espaço sobrando", () => numeros(filtrar(EXEMPLO, " projetor ")), [2]);
conferir("filtrar: texto vazio traz todos", () => numeros(filtrar(EXEMPLO, "")), [1, 2, 3]);
conferir("ordenar: quem vence antes vem primeiro", () => numeros(ordenar(EXEMPLO)), [3, 2, 1]);
conferir("ordenar: a lista original não muda", () => { ordenar(EXEMPLO); return numeros(EXEMPLO); }, [1, 2, 3]);
conferir("contarPorSala", () => contarPorSala(EXEMPLO), { "Lab 2": 2, "Sala 105": 1 });
conferir("resumir", () => resumir(EXEMPLO, "2027-06-09T11:00"), "abertos: 2 | atrasados: 1 | no prazo: 1");
conferir("conferirChamado: tudo certo", () => conferirChamado(certo), {});
conferir("conferirChamado: sala só com espaços", () => conferirChamado({ ...certo, sala: "   " }), { sala: "Escreva a sala, como Lab 2 ou 105" });
conferir("conferirChamado: problema curto demais", () => Object.keys(conferirChamado({ ...certo, problema: "oi" })), ["problema"]);
conferir("conferirChamado: nada marcado nem escrito", () => Object.keys(conferirChamado({ sala: "", problema: "" })), ["sala", "problema", "salaInteira", "impede"]);
