// Chamados inventados, usados só pelos testes.
import type { Chamado, Eu, Passo } from "./esquemas";

export const chamadosDeExemplo: Chamado[] = [
  {
    numero: 1, sala: "Biblioteca", problema: "A impressora puxa duas folhas", prioridade: "baixa",
    situacao: "ABERTO", abertoEm: "2027-08-23T09:15:00", venceEm: "2027-08-28T09:15:00", atrasado: false, abertoPor: "Ana", atendidoPor: null,
  },
  {
    numero: 2, sala: "Lab 2", problema: "Sem internet em todos os computadores", prioridade: "alta",
    situacao: "ABERTO", abertoEm: "2027-08-23T07:40:00", venceEm: "2027-08-23T09:40:00", atrasado: true, abertoPor: "Bruno", atendidoPor: null,
  },
  {
    numero: 3, sala: "Secretaria", problema: "O teclado parou", prioridade: "média",
    situacao: "EM_ATENDIMENTO", abertoEm: "2027-08-23T10:00:00", venceEm: "2027-08-24T10:00:00", atrasado: false, abertoPor: "Ana", atendidoPor: "Dani",
  },
  {
    numero: 4, sala: "Lab 2", problema: "Falta um cabo de vídeo", prioridade: "baixa",
    situacao: "FECHADO", abertoEm: "2027-08-20T08:00:00", venceEm: "2027-08-25T08:00:00", atrasado: false, abertoPor: null, atendidoPor: null,
  },
];

export const ANA: Eu = { usuario: "ana", nome: "Ana", papel: "SOLICITANTE" };
export const CARLA: Eu = { usuario: "carla", nome: "Carla", papel: "TECNICO" };
export const DAVI: Eu = { usuario: "davi", nome: "Davi", papel: "COORDENACAO" };

export const HISTORIA: Passo[] = [
  { acao: "ABERTO", quando: "2027-08-23T10:00:00" },
  { acao: "ASSUMIDO", quando: "2027-08-23T10:32:00" },
];
