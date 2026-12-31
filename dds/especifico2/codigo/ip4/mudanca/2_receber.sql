-- A sala de chegada: a mala é aberta aqui, longe da casa nova.
DROP SCHEMA IF EXISTS chegada CASCADE;
CREATE SCHEMA chegada;
CREATE TABLE chegada.mala (foto JSONB NOT NULL);

-- Cole o conteúdo do velha.json no lugar de COLE_AQUI. Os dois $mala$ ficam: eles marcam onde o texto começa e acaba.
INSERT INTO chegada.mala VALUES ($mala$COLE_AQUI$mala$);

-- A mala vista como tabela.
CREATE VIEW chegada.chamado AS
    SELECT c.*, item AS original
    FROM chegada.mala, jsonb_array_elements(foto->'chamados') AS item,
         jsonb_to_record(item) AS c(numero INTEGER, sala TEXT, problema TEXT, prioridade TEXT,
                                    aberto_em TIMESTAMP, situacao TEXT, tecnico TEXT);

-- Quem é quem: a matrícula da 1.0 e a conta da 2.0. Quem não tem conta fica sem par, e isso é uma decisão.
CREATE TABLE chegada.de_para (matricula TEXT PRIMARY KEY, usuario TEXT);
INSERT INTO chegada.de_para VALUES ('T03', 'carla'), ('T07', 'davi'), ('T11', NULL);

-- A cópia abriu? Compare com a casa velha.
SELECT count(*) AS na_mala, min(numero) AS primeiro, max(numero) AS ultimo FROM chegada.chamado;
