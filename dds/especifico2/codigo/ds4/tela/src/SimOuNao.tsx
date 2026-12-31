type Props = {
  nome: string;
  pergunta: string;
  valor: boolean | null;
  erro?: string;
  aoMudar: (valor: boolean) => void;
};

/** Uma pergunta de sim ou não. Enquanto ninguém responde, o valor é null. */
export default function SimOuNao({ nome, pergunta, valor, erro, aoMudar }: Props) {
  return (
    <fieldset aria-describedby={erro ? `erro-${nome}` : undefined}>
      <legend>{pergunta}</legend>
      <label>
        <input type="radio" name={nome} checked={valor === true} onChange={() => aoMudar(true)} /> Sim
      </label>
      <label>
        <input type="radio" name={nome} checked={valor === false} onChange={() => aoMudar(false)} /> Não
      </label>
      {erro && <p className="erro" id={`erro-${nome}`}>{erro}</p>}
    </fieldset>
  );
}
