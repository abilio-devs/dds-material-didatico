-- Para casa, Tarefa 2: reserva das salas e laboratórios, como ficaria no BD4 (sem regras novas).
-- Rode no esquema reservas. Depois escreva a sua migração 05_reservas.sql.
DROP SCHEMA IF EXISTS reservas CASCADE;
CREATE SCHEMA reservas;
SET search_path TO reservas;

CREATE TABLE sala (
    codigo     VARCHAR(10) PRIMARY KEY,       -- LAB-3, 204
    capacidade INTEGER     NOT NULL           -- lugares
);

CREATE TABLE reserva (
    id_reserva  INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo_sala VARCHAR(10)  NOT NULL REFERENCES sala (codigo),
    professor   VARCHAR(100) NOT NULL,
    inicio      TIMESTAMP    NOT NULL,
    fim         TIMESTAMP    NOT NULL,
    status      VARCHAR(15)  NOT NULL DEFAULT 'confirmada'
);

INSERT INTO sala (codigo, capacidade) VALUES ('LAB-3', 32), ('204', 40);
INSERT INTO reserva (codigo_sala, professor, inicio, fim) VALUES
    ('LAB-3', 'Prof. Denise Lopes', '2026-12-22 07:30', '2026-12-22 09:10'),
    ('204',   'Prof. Caio Nunes',   '2026-12-22 09:30', '2026-12-22 11:10');
