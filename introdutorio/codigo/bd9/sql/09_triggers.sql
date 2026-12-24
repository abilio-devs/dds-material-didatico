-- Triggers do help desk (capítulo BD9): o banco reage sozinho.
-- Rode inteiro DEPOIS do 09_funcoes.sql. Pode rodar de novo (CREATE OR REPLACE TRIGGER, do PostgreSQL 14 em diante).
-- Duas peças em cada trigger, NESTA ORDEM: primeiro a função (o QUÊ), depois o trigger (QUANDO).
-- NEW = a linha como vai ficar; OLD = a linha como estava.
-- BEFORE ainda muda a linha (escreve em NEW). AFTER só reage (a linha já foi gravada).

-- T1. Fechou, grava a hora; reabriu, apaga a hora. Ninguém precisa lembrar.
--     (É a regra do Desafio do BD5: fechado tem data, aberto não tem.)
--     A data de fechamento é SEMPRE a do relógio do banco: a data digitada é trocada.
CREATE OR REPLACE FUNCTION fn_registrar_fechamento()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
    IF NEW.status = 'fechado' AND OLD.status <> 'fechado' THEN
        NEW.data_fechamento := CURRENT_TIMESTAMP;     -- fechou agora: o relógio do servidor
    ELSIF NEW.status = 'fechado' THEN
        NEW.data_fechamento := OLD.data_fechamento;   -- já estava fechado: a data gravada não muda
    ELSE
        NEW.data_fechamento := NULL;                  -- aberto ou reaberto: ainda não fechou
    END IF;
    RETURN NEW;                                       -- o banco grava o NEW
END;
$$;

-- Dispara quando o UPDATE mexe no status OU na data de fechamento.
CREATE OR REPLACE TRIGGER trg_chamado_fechamento
BEFORE UPDATE OF status, data_fechamento ON chamado
FOR EACH ROW
EXECUTE FUNCTION fn_registrar_fechamento();
