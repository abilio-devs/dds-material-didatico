-- Lista, exercício 3: este script tem CINCO erros. O banco mostra um de cada vez.
-- Rode tudo (Alt+X), leia a mensagem, corrija só aquele erro e rode de novo.
-- Antes de cada nova tentativa, rode as duas primeiras linhas, que limpam o esquema.
DROP SCHEMA IF EXISTS biblioteca CASCADE;   -- limpa o rascunho (só este esquema)
CREATE SCHEMA biblioteca;
SET search_path TO biblioteca;

CREATE TABLE reserva (
    id_reserva   INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_leitor    INTEGER     NOT NULL REFERENCES leitor (id_leitor),
    isbn_livro   VARCHAR(13) NOT NULL REFERENCES livro (isbn),
    data_reserva DATE        NOT NULL DEFAULT CURRENT_DATE,
    atendida     BOOLEAN     NOT NULL DEFAULT falso
);

CREATE TABLE leitor (
    id_leitor INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    email     VARCHAR(120),
);

CREATE TABLE livro (
    isbn    VARCHAR(13)  PRIMARY KEY,
    titulo  VARCHAR(150) NOT NULL,
    paginas INTERGER
);

CREATE TABLE exemplar (
    isbn_livro   VARCHAR(13) PRIMARY KEY REFERENCES livro (isbn),
    num_exemplar INTEGER     PRIMARY KEY,
    situacao     VARCHAR(20) NOT NULL DEFAULT 'disponivel'
);
