-- Lista 11: as 10 tabelas do help desk em ordem alfabética. Assim, não roda.
-- Reordene os blocos (sem mudar nada dentro deles) até rodar sem erro no esquema ordem.
DROP SCHEMA IF EXISTS ordem CASCADE;
CREATE SCHEMA ordem;
SET search_path TO ordem;

CREATE TABLE andamento (
    numero_chamado INTEGER   REFERENCES chamado (numero),
    sequencia      INTEGER,
    data_hora      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    texto          TEXT      NOT NULL,
    PRIMARY KEY (numero_chamado, sequencia)
);

CREATE TABLE categoria (
    id_categoria INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome         VARCHAR(50) NOT NULL
);

CREATE TABLE chamado (
    numero           INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    descricao        TEXT        NOT NULL,
    sala             VARCHAR(20) NOT NULL,
    nivel_prioridade VARCHAR(10) NOT NULL REFERENCES prioridade (nivel),
    status           VARCHAR(20) NOT NULL DEFAULT 'aberto',
    -- TIMESTAMP, e não DATE: o prazo da prioridade alta é de 2 horas
    data_abertura    TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario       INTEGER     NOT NULL REFERENCES usuario (id_usuario),
    id_categoria     INTEGER     REFERENCES categoria (id_categoria)  -- vazio até a triagem
);

CREATE TABLE chamado_equipamento (
    numero_chamado         INTEGER     REFERENCES chamado (numero),
    patrimonio_equipamento VARCHAR(10) REFERENCES equipamento (patrimonio),
    observacao             TEXT,        -- opcional: o técnico escreve depois
    PRIMARY KEY (numero_chamado, patrimonio_equipamento)
);

CREATE TABLE chamado_tecnico (
    numero_chamado    INTEGER     REFERENCES chamado (numero),
    matricula_tecnico VARCHAR(10) REFERENCES tecnico (matricula),
    data_atendimento  DATE        NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (numero_chamado, matricula_tecnico)
);

CREATE TABLE equipamento (
    patrimonio VARCHAR(10) PRIMARY KEY,
    tipo       VARCHAR(40) NOT NULL,
    sala       VARCHAR(20)              -- opcional: notebook do carrinho não tem sala fixa
);

CREATE TABLE prioridade (
    nivel VARCHAR(10) PRIMARY KEY,      -- alta, média, baixa
    prazo INTEGER     NOT NULL          -- em horas: alta = 2, média = 24, baixa = 120
);

CREATE TABLE tecnico (
    matricula VARCHAR(10)  PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    email     VARCHAR(120) NOT NULL
);

CREATE TABLE telefone_usuario (
    id_usuario INTEGER     REFERENCES usuario (id_usuario),
    telefone   VARCHAR(20),             -- texto: tem parênteses, traço e zero à esquerda
    PRIMARY KEY (id_usuario, telefone)
);

CREATE TABLE usuario (
    id_usuario INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    email      VARCHAR(120) NOT NULL,
    setor      VARCHAR(50)              -- opcional: visitante e terceirizado não têm setor
);
