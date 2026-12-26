-- As tabelas do help desk em Java. Rode duas vezes: uma com cada esquema.
-- Primeiro como está (app); depois troque "app" por "teste" nas duas linhas abaixo.
CREATE SCHEMA app;
SET search_path TO app;

CREATE SEQUENCE numero_chamado;

CREATE TABLE tecnico (
    matricula TEXT PRIMARY KEY,
    nome      TEXT NOT NULL
);

CREATE TABLE chamado (
    numero       INTEGER PRIMARY KEY,
    tipo         TEXT NOT NULL,
    sala         TEXT NOT NULL,
    problema     TEXT NOT NULL,
    prioridade   TEXT NOT NULL CHECK (prioridade IN ('alta', 'média', 'baixa')),
    aberto_em    TIMESTAMP NOT NULL,
    situacao     TEXT NOT NULL CHECK (situacao IN ('ABERTO', 'EM_ATENDIMENTO', 'RESOLVIDO', 'FECHADO')),
    tecnico      TEXT REFERENCES tecnico,
    resolvido_em TIMESTAMP,
    fechado_em   TIMESTAMP,
    patrimonio   TEXT,
    aparelho     TEXT,
    espera_peca  BOOLEAN NOT NULL DEFAULT FALSE,
    aula         TIMESTAMP,
    autorizado   BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE comentario (
    id      INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    chamado INTEGER NOT NULL REFERENCES chamado,
    autor   TEXT NOT NULL,
    texto   TEXT NOT NULL
);

INSERT INTO tecnico (matricula, nome) VALUES ('T03', 'Carla'), ('T07', 'Davi');
