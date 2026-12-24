-- Lista, exercício 12: revisão de código. Um colega escreveu esta migração para o help desk.
-- Ela RODA SEM ERRO, mas tem problemas. Para não mexer no seu banco, tudo vai no esquema revisao:
-- a primeira parte recria as 10 tabelas do BD4 lá; a segunda é a migração do colega.
DROP SCHEMA IF EXISTS revisao CASCADE;
CREATE SCHEMA revisao;
SET search_path TO revisao;

-- ===== Parte 1: as tabelas do BD4 (não mexa) =====
CREATE TABLE usuario (
    id_usuario INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    email      VARCHAR(120) NOT NULL,
    setor      VARCHAR(50)              -- opcional: visitante e terceirizado não têm setor
);

-- A matrícula já existe na escola (T-014): quem cadastra digita, por isso não é IDENTITY.
CREATE TABLE tecnico (
    matricula VARCHAR(10)  PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    email     VARCHAR(120) NOT NULL
);

CREATE TABLE categoria (
    id_categoria INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome         VARCHAR(50) NOT NULL
);

-- O dicionário prazos do LP10 virou tabela (3FN, BD3).
CREATE TABLE prioridade (
    nivel VARCHAR(10) PRIMARY KEY,      -- alta, média, baixa
    prazo INTEGER     NOT NULL          -- em horas: alta = 2, média = 24, baixa = 120
);

-- O patrimônio vem na etiqueta (PAT-0311): é texto, não número.
CREATE TABLE equipamento (
    patrimonio VARCHAR(10) PRIMARY KEY,
    tipo       VARCHAR(40) NOT NULL,
    sala       VARCHAR(20)              -- opcional: notebook do carrinho não tem sala fixa
);

-- 2. Tabelas com FK (cada uma depois das tabelas para onde aponta)

-- Multivalorado do BD2: um telefone por linha.
CREATE TABLE telefone_usuario (
    id_usuario INTEGER     REFERENCES usuario (id_usuario),
    telefone   VARCHAR(20),             -- texto: tem parênteses, traço e zero à esquerda
    PRIMARY KEY (id_usuario, telefone)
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

-- Associativa do N:N chamado-equipamento: a PK é o par.
CREATE TABLE chamado_equipamento (
    numero_chamado         INTEGER     REFERENCES chamado (numero),
    patrimonio_equipamento VARCHAR(10) REFERENCES equipamento (patrimonio),
    observacao             TEXT,        -- opcional: o técnico escreve depois
    PRIMARY KEY (numero_chamado, patrimonio_equipamento)
);

-- Associativa do N:N chamado-técnico.
CREATE TABLE chamado_tecnico (
    numero_chamado    INTEGER     REFERENCES chamado (numero),
    matricula_tecnico VARCHAR(10) REFERENCES tecnico (matricula),
    data_atendimento  DATE        NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (numero_chamado, matricula_tecnico)
);

-- Entidade fraca: a sequência só é única dentro do chamado.
CREATE TABLE andamento (
    numero_chamado INTEGER   REFERENCES chamado (numero),
    sequencia      INTEGER,
    data_hora      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    texto          TEXT      NOT NULL,
    PRIMARY KEY (numero_chamado, sequencia)
);

-- ===== Parte 2: a migração do colega (revise esta parte) =====
BEGIN;
ALTER TABLE prioridade ADD CONSTRAINT ck_prioridade_prazo CHECK (prazo >= 0);
ALTER TABLE chamado ADD CONSTRAINT ck_chamado_status CHECK (status IN ('aberto', 'fechado'));
ALTER TABLE usuario ALTER COLUMN email TYPE VARCHAR(254);
ALTER TABLE usuario ADD CONSTRAINT uq_usuario_email UNIQUE (nome);
ALTER TABLE tecnico ALTER COLUMN email TYPE VARCHAR(254);
ALTER TABLE tecnico ADD CONSTRAINT uq_tecnico_email UNIQUE (email);
ALTER TABLE categoria ADD CONSTRAINT uq_categoria_nome UNIQUE (nome);
ALTER TABLE chamado ADD COLUMN data_fechamento TIMESTAMP;
ALTER TABLE chamado ADD CONSTRAINT ck_chamado_fechamento CHECK (data_fechamento >= data_abertura);
ALTER TABLE chamado ADD COLUMN detalhes_tecnicos JSONB;
ALTER TABLE chamado ADD CONSTRAINT ck_chamado_detalhes_tecnicos CHECK (jsonb_typeof(detalhes_tecnicos) = 'object');
ALTER TABLE telefone_usuario DROP CONSTRAINT telefone_usuario_id_usuario_fkey;
ALTER TABLE telefone_usuario ADD CONSTRAINT telefone_usuario_id_usuario_fkey
    FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario) ON DELETE CASCADE;
ALTER TABLE chamado DROP CONSTRAINT chamado_id_usuario_fkey;
ALTER TABLE chamado ADD CONSTRAINT chamado_id_usuario_fkey
    FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario) ON DELETE CASCADE;
COMMIT;
