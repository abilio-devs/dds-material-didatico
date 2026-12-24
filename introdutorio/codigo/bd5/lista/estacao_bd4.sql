-- Ponto de partida da Lista: a estação como ficou no BD4 (Lista 8). Apaga e recria o esquema.
DROP SCHEMA IF EXISTS estacao CASCADE;
CREATE SCHEMA IF NOT EXISTS estacao;
SET search_path TO estacao;

CREATE TABLE leitura (
    sessao     VARCHAR(30),                  -- 2027-10-05-lab2
    t_s        INTEGER,                      -- segundos desde o início da sessão
    temp_c     NUMERIC(4,1) NOT NULL,        -- -40.0 a 80.0: uma casa, até 999.9
    umid_pct   NUMERIC(4,1) NOT NULL,        -- 0.0 a 100.0
    luz_pct    INTEGER      NOT NULL,        -- 0 a 100, sem casas
    ventilador BOOLEAN      NOT NULL,        -- 0 ou 1 no CSV: ligado ou não
    alerta     BOOLEAN      NOT NULL,
    PRIMARY KEY (sessao, t_s)
);
