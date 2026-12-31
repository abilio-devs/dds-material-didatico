"""Lê o dados.csv e escreve o preparar.sql, que deixa o banco de teste sempre igual. Uso: python gerar_dados.py"""
import csv
from pathlib import Path

INICIO = """-- Escrito pelo gerar_dados.py. Não edite: mude o dados.csv.
-- Apaga TODOS os chamados e põe os de teste. Só roda num banco com "teste" no nome.
-- Entre BEGIN e COMMIT é tudo ou nada: se a proteção reclamar, nada muda.
BEGIN;
DO $$
BEGIN
    IF current_database() NOT LIKE '%teste%' THEN
        RAISE EXCEPTION 'este é o banco %, e não o de teste: nada foi apagado', current_database();
    END IF;
END $$;
SET search_path TO app;
TRUNCATE comentario, chamado;
"""
AGORA = "(now() AT TIME ZONE 'America/Sao_Paulo')"


def texto(valor):
    """Um texto entre aspas simples do SQL. A aspa de dentro é dobrada. Vazio vira NULL."""
    return valor   # TODO: escreva aqui


def instante(horas):
    """O momento de `horas` atrás, para os dados nunca envelhecerem. Vazio vira NULL."""
    return horas   # TODO: escreva aqui


def linha(chamado):
    """O INSERT de um chamado."""
    valores = [chamado["numero"], "'comum'", texto(chamado["sala"]), texto(chamado["problema"]),
               texto(chamado["prioridade"]), instante(chamado["horas_aberto"]), texto(chamado["situacao"]),
               texto(chamado["tecnico"]), instante(chamado["horas_resolvido"])]
    return ("INSERT INTO chamado (numero, tipo, sala, problema, prioridade, aberto_em, situacao, tecnico, resolvido_em)\n"
            f"VALUES ({', '.join(valores)});  -- {chamado['para_que']}\n")


def montar(chamados):
    """O arquivo inteiro. O próximo número vem depois do maior."""
    proximo = max(int(chamado["numero"]) for chamado in chamados) + 1
    return INICIO + "".join(map(linha, chamados)) + f"ALTER SEQUENCE numero_chamado RESTART WITH {proximo};\nCOMMIT;\n"


def main():
    with Path("dados.csv").open(encoding="utf-8-sig", newline="") as aberto:
        chamados = list(csv.DictReader(aberto, delimiter=";"))
    Path("preparar.sql").write_text(montar(chamados), encoding="utf-8")
    print(f"preparar.sql: {len(chamados)} chamados")


if __name__ == "__main__":
    main()
