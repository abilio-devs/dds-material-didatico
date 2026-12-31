// Dados inventados e um servidor de mentira. No DS5, a API ocupa este lugar.
import type { Chamado, NovoChamado, Prioridade } from "./tipos";

export const chamadosDeExemplo: Chamado[] = [
  {
    numero: 1, sala: "Biblioteca", problema: "A impressora puxa duas folhas", prioridade: "baixa",
    situacao: "ABERTO", abertoEm: "2027-08-23T09:15:00", venceEm: "2027-08-28T09:15:00", atrasado: false,
  },
  {
    numero: 2, sala: "Lab 2", problema: "Sem internet em todos os computadores", prioridade: "alta",
    situacao: "ABERTO", abertoEm: "2027-08-23T07:40:00", venceEm: "2027-08-23T09:40:00", atrasado: true,
  },
  {
    numero: 3, sala: "Secretaria", problema: "O teclado parou", prioridade: "média",
    situacao: "EM_ATENDIMENTO", abertoEm: "2027-08-23T10:00:00", venceEm: "2027-08-24T10:00:00", atrasado: false,
  },
  {
    numero: 4, sala: "Lab 2", problema: "Falta um cabo de vídeo", prioridade: "baixa",
    situacao: "FECHADO", abertoEm: "2027-08-20T08:00:00", venceEm: "2027-08-25T08:00:00", atrasado: false,
  },
];

const HORAS: Record<Prioridade, number> = { alta: 2, média: 24, baixa: 120 };

function texto(data: Date): string {
  const dois = (n: number) => String(n).padStart(2, "0");
  return `${data.getFullYear()}-${dois(data.getMonth() + 1)}-${dois(data.getDate())}`
    + `T${dois(data.getHours())}:${dois(data.getMinutes())}:${dois(data.getSeconds())}`;
}

/** Faz o papel do servidor: dá o número, a prioridade e o prazo. */
export function abrirDeMentira(novo: NovoChamado, numero: number, agora = new Date()): Chamado {
  const prioridade: Prioridade = novo.salaInteira ? "alta" : novo.impede ? "média" : "baixa";
  const vence = new Date(agora);
  vence.setHours(vence.getHours() + HORAS[prioridade]);
  return {
    numero, sala: novo.sala.trim(), problema: novo.problema.trim(), prioridade,
    situacao: "ABERTO", abertoEm: texto(agora), venceEm: texto(vence), atrasado: false,
  };
}
