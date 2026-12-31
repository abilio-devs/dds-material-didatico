import { useEffect, useState } from "react";
import { abrirChamado, listarChamados, mudarChamado, SemSessao } from "./api";
import type { Acao } from "./Cartao";
import Fila from "./Fila";
import Formulario from "./Formulario";
import type { Chamado, Envio } from "./tipos";

type Props = { atende: boolean; aoPerderSessao: () => void };

type Carga =
  | { fase: "carregando" }
  | { fase: "falhou"; mensagem: string }
  | { fase: "pronto"; chamados: Chamado[] };

export default function Painel({ atende, aoPerderSessao }: Props) {
  const [carga, setCarga] = useState<Carga>({ fase: "carregando" });
  const [aviso, setAviso] = useState("");

  async function carregar() {
    setCarga({ fase: "carregando" });
    try {
      setCarga({ fase: "pronto", chamados: await listarChamados() });
    } catch (erro) {
      if (erro instanceof SemSessao) {
        aoPerderSessao();
      }
      setCarga({ fase: "falhou", mensagem: (erro as Error).message });
    }
  }

  useEffect(() => {
    carregar();
  }, []);

  async function abrir(novo: Envio) {
    try {
      const aberto = await abrirChamado(novo);
      setCarga((atual) => atual.fase === "pronto"
        ? { fase: "pronto", chamados: [...atual.chamados.filter((um) => um.numero !== aberto.numero), aberto] }
        : atual);
    } catch (erro) {
      if (erro instanceof SemSessao) {
        aoPerderSessao();
      }
      throw erro;
    }
  }

  async function mudar(numero: number, acao: Acao) {
    setAviso("");
    try {
      const mudado = await mudarChamado(numero, acao);
      setCarga((atual) => atual.fase === "pronto"
        ? { fase: "pronto", chamados: atual.chamados.map((um) => um.numero === numero ? mudado : um) }
        : atual);
    } catch (erro) {
      setAviso(`Chamado ${numero}: ${(erro as Error).message}`);
      await carregar();
    }
  }

  return (
    <>
      <Formulario aoAbrir={abrir} />
      {aviso && <p className="erro" role="alert">{aviso}</p>}
      {carga.fase === "carregando" && <p role="status">Buscando os chamados…</p>}
      {carga.fase === "falhou" && (
        <div role="alert">
          <p className="erro">{carga.mensagem}</p>
          <button onClick={carregar}>Tentar de novo</button>
        </div>
      )}
      {carga.fase === "pronto" && (
        <>
          <Fila chamados={carga.chamados} aoMudar={atende ? mudar : undefined} />
          <button onClick={carregar}>Atualizar a fila</button>
        </>
      )}
    </>
  );
}
