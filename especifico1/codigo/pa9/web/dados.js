// Dados inventados, para a página ter o que mostrar. No PA10, eles vêm do Java.
// O relógio desta página está parado, para o resultado ser sempre o mesmo.
const AGORA = "2027-06-09T11:00";

const CHAMADOS_DE_EXEMPLO = [
  { numero: 40, sala: "Secretaria", problema: "Impressora sem toner", prioridade: "média",
    abertoEm: "2027-06-08T10:00", situacao: "RESOLVIDO", tecnico: "Carla" },
  { numero: 41, sala: "Lab 2", problema: "Sem internet", prioridade: "alta",
    abertoEm: "2027-06-09T08:00", situacao: "ABERTO", tecnico: null },
  { numero: 42, sala: "Sala 105", problema: "Projetor sem som", prioridade: "média",
    abertoEm: "2027-06-09T09:00", situacao: "EM_ATENDIMENTO", tecnico: "Carla" },
  { numero: 43, sala: "Biblioteca", problema: "Trocar o teclado", prioridade: "baixa",
    abertoEm: "2027-06-08T14:00", situacao: "ABERTO", tecnico: null }
];
