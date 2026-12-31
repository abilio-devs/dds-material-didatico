-- Abre a cópia num banco NOVO, em que só o Flyway passou. Cole a foto no lugar de COLE_AQUI.
BEGIN;

CREATE TEMP TABLE mala (foto JSONB NOT NULL) ON COMMIT DROP;
INSERT INTO mala VALUES ($mala$COLE_AQUI$mala$);

-- A tranca: um banco com contas não é um banco novo. Aqui, tudo para e nada muda.
DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM v2.conta) THEN
        RAISE EXCEPTION 'Este banco já tem contas. Confira o nome do projeto, no alto da tela.';
    END IF;
END $$;

-- Os chamados de exemplo que o V1 criou saem para dar lugar aos de verdade.
DELETE FROM v2.passo;
DELETE FROM v2.chamado;

-- Ninguém entra com esta senha: cada pessoa recebe uma nova. E cada sensor, uma chave nova.
INSERT INTO v2.conta OVERRIDING SYSTEM VALUE
    SELECT c.* FROM mala, jsonb_array_elements(foto->'conta') AS item,
        jsonb_populate_record(NULL::v2.conta, item || '{"senha": "{bcrypt}trocar"}') AS c;
INSERT INTO v2.aparelho OVERRIDING SYSTEM VALUE
    SELECT a.* FROM mala, jsonb_array_elements(foto->'aparelho') AS item,
        jsonb_populate_record(NULL::v2.aparelho,
            item || jsonb_build_object('chave', encode(sha256(gen_random_uuid()::text::bytea), 'hex'))) AS a;
INSERT INTO v2.chamado SELECT c.* FROM mala, jsonb_populate_recordset(NULL::v2.chamado, foto->'chamado') AS c;
INSERT INTO v2.passo SELECT p.* FROM mala, jsonb_populate_recordset(NULL::v2.passo, foto->'passo') AS p;

COMMIT;

SELECT (SELECT count(*) FROM v2.chamado) AS chamados, (SELECT count(*) FROM v2.conta) AS contas;
