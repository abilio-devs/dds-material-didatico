-- Quatro das tabelas do help desk, resumidas para caber numa página.
CREATE TABLE usuario (
    id_usuario INTEGER PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    setor      VARCHAR(50)
);

CREATE TABLE tecnico (
    matricula VARCHAR(10)  PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL
);

CREATE TABLE chamado (
    numero           INTEGER     PRIMARY KEY,
    descricao        TEXT        NOT NULL,
    sala             VARCHAR(20) NOT NULL,
    nivel_prioridade VARCHAR(10) NOT NULL,
    status           VARCHAR(20) NOT NULL
        CHECK (status IN ('aberto', 'em atendimento', 'fechado')),
    id_usuario       INTEGER     NOT NULL REFERENCES usuario (id_usuario)
);

CREATE TABLE andamento (
    numero_chamado INTEGER REFERENCES chamado (numero),
    sequencia      INTEGER,
    texto          TEXT NOT NULL,
    PRIMARY KEY (numero_chamado, sequencia)
);

INSERT INTO usuario VALUES (1, 'Ana', 'Biblioteca'), (2, 'Bruno', 'Professores');
INSERT INTO tecnico VALUES ('T-014', 'Carla');
INSERT INTO chamado VALUES
    (41, 'Sem internet', 'Lab 2', 'alta', 'em atendimento', 2),
    (42, 'Mouse sem pilha', 'Biblioteca', 'baixa', 'aberto', 1),
    (43, 'Computador 5 trava', 'Lab 2', 'média', 'fechado', 2);
INSERT INTO andamento VALUES
    (41, 1, 'Roteador desligado da tomada'),
    (41, 2, 'Religado, em observação'),
    (43, 1, 'Memória trocada');
