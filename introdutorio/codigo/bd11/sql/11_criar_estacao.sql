-- Capítulo BD11: as tabelas da estação, no esquema estacao.
-- Antes, no DBeaver (uma vez):  CREATE SCHEMA IF NOT EXISTS estacao;  SET search_path TO estacao;
-- Apaga a leitura de teste do BD4/BD5 (3 a 6 linhas) e cria tudo de novo.
-- Nomes das regras: ck_ = CHECK, uq_ = UNIQUE, ix_ = índice (como no BD5).

DROP TABLE IF EXISTS leitura;
DROP TABLE IF EXISTS sessao;

-- Uma sessão = uma vez que a placa foi ligada. O início vem do sessoes.csv.
CREATE TABLE sessao (
    codigo VARCHAR(30) PRIMARY KEY,           -- 2026-12-08-lab2
    inicio TIMESTAMP   NOT NULL,              -- a hora em que a placa ligou (t_s = 0)
    local  VARCHAR(30) NOT NULL               -- Lab 2
);

CREATE TABLE leitura (
    id_leitura    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo_sessao VARCHAR(30)  NOT NULL REFERENCES sessao (codigo),
    t_s           INTEGER      NOT NULL,      -- segundos desde que a placa ligou
    data_hora     TIMESTAMP    NOT NULL,      -- criada pelo ETL: inicio + t_s
    temp_c        NUMERIC(4,1) NOT NULL,
    umid_pct      NUMERIC(4,1) NOT NULL,
    luz_pct       INTEGER      NOT NULL,
    ventilador    BOOLEAN      NOT NULL,
    alerta        BOOLEAN      NOT NULL,
    CONSTRAINT ck_leitura_t_s      CHECK (t_s >= 0),
    CONSTRAINT ck_leitura_temp_c   CHECK (temp_c BETWEEN -40 AND 80),
    CONSTRAINT ck_leitura_umid_pct CHECK (umid_pct BETWEEN 0 AND 100),
    CONSTRAINT ck_leitura_luz_pct  CHECK (luz_pct BETWEEN 0 AND 100),
    CONSTRAINT uq_leitura_sessao_t_s UNIQUE (codigo_sessao, t_s)
);

-- A série temporal é consultada pelo tempo: "de tal hora a tal hora".
CREATE INDEX ix_leitura_data_hora ON leitura (data_hora);
