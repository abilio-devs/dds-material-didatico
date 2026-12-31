// Os mesmos nomes que a API do DS3 usa no JSON.
export type Prioridade = "alta" | "média" | "baixa";
export type Situacao = "ABERTO" | "EM_ATENDIMENTO" | "RESOLVIDO" | "FECHADO";

export type Chamado = {
  numero: number;
  sala: string;
  problema: string;
  prioridade: Prioridade;
  situacao: Situacao;
  abertoEm: string;
  venceEm: string;
  atrasado: boolean;
};

export type NovoChamado = {
  sala: string;
  problema: string;
  salaInteira: boolean | null;
  impede: boolean | null;
};

/** Uma mensagem por campo. Campo certo não aparece. */
export type Erros = Partial<Record<keyof NovoChamado, string>>;
