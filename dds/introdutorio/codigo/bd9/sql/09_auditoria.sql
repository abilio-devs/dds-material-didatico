-- Auditoria do chamado (capítulo BD9): quem mudou ou apagou o quê, e quando.
-- Rode inteiro DEPOIS do 09_triggers.sql. Pode rodar de novo (IF NOT EXISTS, OR REPLACE).
-- LGPD: o log copia a linha inteira (descrição e id_usuario): ele também é dado pessoal.
-- Por isso ninguém recebe GRANT nele (só o dono lê), e a escola decide por quanto tempo guarda.

-- A tabela de log. SEM FK para chamado, de propósito: o registro de um DELETE tem de ficar
-- depois que o chamado sumiu (uma FK recusaria o DELETE, ou apagaria o log junto).
CREATE TABLE IF NOT EXISTS auditoria_chamado (
    id_auditoria   BIGINT      GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    numero_chamado INTEGER     NOT NULL,
    operacao       VARCHAR(6)  NOT NULL CHECK (operacao IN ('UPDATE', 'DELETE')),
    usuario_banco  VARCHAR(63) NOT NULL DEFAULT session_user,   -- quem conectou de verdade
    data_hora      TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    antes          JSONB       NOT NULL,                        -- a linha como estava (OLD)
    depois         JSONB                                        -- como ficou (NEW); vazio no DELETE
);

-- A função de trigger. TG_OP diz qual comando disparou ('UPDATE' ou 'DELETE').
-- SECURITY DEFINER: roda com as permissões do DONO da função, e não de quem fez o UPDATE.
-- Sem isso, o técnico (que não pode escrever no log) receberia "permission denied" ao
-- fechar um chamado. O SET search_path fixa onde a função procura as tabelas.
CREATE OR REPLACE FUNCTION fn_auditar_chamado()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path FROM CURRENT
AS $$
BEGIN
    IF TG_OP = 'UPDATE' THEN
        INSERT INTO auditoria_chamado (numero_chamado, operacao, antes, depois)
        VALUES (OLD.numero, TG_OP, to_jsonb(OLD), to_jsonb(NEW));
    ELSIF TG_OP = 'DELETE' THEN
        INSERT INTO auditoria_chamado (numero_chamado, operacao, antes)
        VALUES (OLD.numero, TG_OP, to_jsonb(OLD));
    END IF;
    RETURN NULL;      -- num trigger AFTER, o retorno é ignorado: a linha já foi gravada
END;
$$;

CREATE OR REPLACE TRIGGER trg_chamado_auditoria
AFTER UPDATE OR DELETE ON chamado
FOR EACH ROW
EXECUTE FUNCTION fn_auditar_chamado();
