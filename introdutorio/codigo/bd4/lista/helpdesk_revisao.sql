-- Lista 10: um colega mandou este script do help desk para revisão. Ele roda sem erro,
-- mas tem problemas. Rode no esquema revisao e passe o conferir_banco.py:
--   python conferir_banco.py bd3/logico_helpdesk.json --esquema revisao
DROP SCHEMA IF EXISTS revisao CASCADE;
CREATE SCHEMA revisao;
SET search_path TO revisao;

CREATE TABLE usuario (
    id_usuario SERIAL PRIMARY KEY,
    nome       VARCHAR(100),
    email      VARCHAR(120),
    setor      VARCHAR(50)
);
CREATE TABLE telefone_usuario (
    id_usuario INTEGER REFERENCES usuario (id_usuario),
    telefone   BIGINT,
    PRIMARY KEY (id_usuario, telefone)
);
CREATE TABLE tecnico (
    matricula VARCHAR(10) PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    email     VARCHAR(120) NOT NULL
);
CREATE TABLE categoria (
    id_categoria SERIAL PRIMARY KEY,
    nome         VARCHAR(50) NOT NULL
);
CREATE TABLE prioridade (
    nivel VARCHAR(10) PRIMARY KEY,
    prazo INTEGER NOT NULL
);
CREATE TABLE chamado (
    numero           SERIAL PRIMARY KEY,
    descricao        TEXT NOT NULL,
    sala             VARCHAR(20) NOT NULL,
    nivel_prioridade VARCHAR(10) NOT NULL REFERENCES prioridade (nivel),
    status           VARCHAR(20) NOT NULL DEFAULT 'aberto',
    data_abertura    VARCHAR(20) NOT NULL,
    id_usuario       INTEGER NOT NULL REFERENCES usuario (id_usuario),
    id_categoria     INTEGER REFERENCES categoria (id_categoria)
);
CREATE TABLE equipamento (
    patrimonio VARCHAR(10) PRIMARY KEY,
    tipo       VARCHAR(40) NOT NULL,
    sala       VARCHAR(20)
);
CREATE TABLE chamado_equipamento (
    numero_chamado         INTEGER REFERENCES chamado (numero),
    patrimonio_equipamento VARCHAR(10) REFERENCES equipamento (patrimonio),
    observacao             TEXT,
    PRIMARY KEY (numero_chamado, patrimonio_equipamento)
);
CREATE TABLE chamado_tecnico (
    numero_chamado    INTEGER REFERENCES chamado (numero),
    matricula_tecnico VARCHAR(10) REFERENCES tecnico (matricula),
    data_atendimento  DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (numero_chamado, matricula_tecnico)
);
CREATE TABLE andamento (
    numero_chamado INTEGER,
    sequencia      INTEGER,
    data_hora      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    texto          TEXT NOT NULL,
    PRIMARY KEY (numero_chamado, sequencia)
);
