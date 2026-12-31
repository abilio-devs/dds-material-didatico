import { useEffect, useState } from "react";
import { versaoNoAr } from "./api";

/** Que versão está no ar. Serve para a pessoa contar à equipe, e não atrapalha se não vier. */
export default function Versao() {
  const [versao, setVersao] = useState("");
  useEffect(() => {
    versaoNoAr().then((saude) => setVersao(saude.versao.slice(0, 7)), () => {});
  }, []);
  return versao && <p className="discreto">Versão {versao}</p>;
}
