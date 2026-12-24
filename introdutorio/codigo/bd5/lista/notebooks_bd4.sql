-- Ponto de partida da Lista: o carrinho de notebooks como ficou no Para casa do BD4.
DROP SCHEMA IF EXISTS notebooks CASCADE;
CREATE SCHEMA IF NOT EXISTS notebooks;
SET search_path TO notebooks;

CREATE TABLE aluno (
    matricula VARCHAR(10)  PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    turma     VARCHAR(10)  NOT NULL          -- 2DS-A
);

CREATE TABLE notebook (
    patrimonio     VARCHAR(10) PRIMARY KEY,  -- PAT-0501
    modelo         VARCHAR(40) NOT NULL,
    com_carregador BOOLEAN     NOT NULL DEFAULT TRUE
);

CREATE TABLE emprestimo (
    id_emprestimo       INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    retirada            TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    devolucao           TIMESTAMP,                  -- vazio enquanto não devolve
    patrimonio_notebook VARCHAR(10) NOT NULL REFERENCES notebook (patrimonio),
    matricula_aluno     VARCHAR(10) NOT NULL REFERENCES aluno (matricula)
);
