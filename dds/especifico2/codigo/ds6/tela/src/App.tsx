import { useEffect, useState } from "react";
import { quemSou, sair, SemSessao } from "./api";
import Entrar from "./Entrar";
import Painel from "./Painel";
import type { Eu } from "./tipos";

type Acesso =
  | { fase: "conferindo" }
  | { fase: "falhou"; mensagem: string }
  | { fase: "fora" }
  | { fase: "dentro"; eu: Eu; sessaoAcabou: boolean };

const PAPEIS = { SOLICITANTE: "solicitante", TECNICO: "equipe técnica" };

export default function App() {
  const [acesso, setAcesso] = useState<Acesso>({ fase: "conferindo" });

  async function conferir() {
    try {
      setAcesso({ fase: "dentro", eu: await quemSou(), sessaoAcabou: false });
    } catch (erro) {
      setAcesso(erro instanceof SemSessao
        ? { fase: "fora" }
        : { fase: "falhou", mensagem: (erro as Error).message });
    }
  }

  useEffect(() => {
    conferir();
  }, []);

  async function despedir() {
    try {
      await sair();
    } finally {
      await conferir();
    }
  }

  const dentro = acesso.fase === "dentro" && !acesso.sessaoAcabou;
  return (
    <>
      <header className="topo">
        <p className="marca">Help Desk 2.0</p>
        {dentro && (
          <p>{acesso.eu.nome}, {PAPEIS[acesso.eu.papel]} <button onClick={despedir}>Sair</button></p>
        )}
      </header>
      <main>
        <h1>Chamados da escola</h1>
        {acesso.fase === "conferindo" && <p role="status">Conferindo quem é você…</p>}
        {acesso.fase === "falhou" && (
          <div role="alert">
            <p className="erro">{acesso.mensagem}</p>
            <button onClick={conferir}>Tentar de novo</button>
          </div>
        )}
        {acesso.fase === "fora" && <Entrar aoEntrar={conferir} />}
        {acesso.fase === "dentro" && (
          <>
            {acesso.sessaoAcabou && (
              <Entrar aviso="A sua sessão acabou. Entre de novo: o que você escreveu está guardado."
                aoEntrar={conferir} />
            )}
            <div hidden={acesso.sessaoAcabou}>
              <Painel key={acesso.eu.usuario}
                aoPerderSessao={() => setAcesso({ ...acesso, sessaoAcabou: true })} />
            </div>
          </>
        )}
      </main>
    </>
  );
}
