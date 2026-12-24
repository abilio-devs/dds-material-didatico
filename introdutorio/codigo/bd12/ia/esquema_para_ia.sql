-- O ESQUEMA do banco do help desk, para colar numa IA (capítulo BD12, Passo 5).
-- Só a estrutura (CREATE TABLE), do jeito que o banco está depois do BD5 e do BD12.
-- NENHUM dado de verdade: nada de INSERT, nada de exportação, nada de string de conexão.
-- Banco: PostgreSQL 16. Nomes em português, sem acento, snake_case.
-- Regra de nomes: a chave estrangeira leva o nome da tabela de onde vem
-- (numero_chamado, matricula_tecnico, patrimonio_equipamento; id_usuario, id_categoria).

CREATE TABLE usuario (
    id_usuario INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    email      VARCHAR(254) NOT NULL UNIQUE,
    setor      VARCHAR(50)
);

CREATE TABLE tecnico (
    matricula VARCHAR(10)  PRIMARY KEY,          -- exemplo: 'T-011'
    nome      VARCHAR(100) NOT NULL,
    email     VARCHAR(254) NOT NULL UNIQUE
);

CREATE TABLE categoria (
    id_categoria INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome         VARCHAR(50) NOT NULL UNIQUE      -- sempre minúsculo: 'rede', 'impressora'
);

CREATE TABLE prioridade (
    nivel VARCHAR(10) PRIMARY KEY,                -- 'alta', 'média', 'baixa'
    prazo INTEGER     NOT NULL CHECK (prazo > 0)  -- em horas
);

CREATE TABLE equipamento (
    patrimonio VARCHAR(10) PRIMARY KEY,           -- exemplo: 'PAT-0311'
    tipo       VARCHAR(40) NOT NULL,
    sala       VARCHAR(20)
);

CREATE TABLE telefone_usuario (
    id_usuario INTEGER REFERENCES usuario (id_usuario) ON DELETE CASCADE,
    telefone   VARCHAR(20),
    PRIMARY KEY (id_usuario, telefone)
);

CREATE TABLE chamado (
    numero            INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    descricao         TEXT        NOT NULL,
    sala              VARCHAR(20) NOT NULL,
    nivel_prioridade  VARCHAR(10) NOT NULL REFERENCES prioridade (nivel),
    status            VARCHAR(20) NOT NULL DEFAULT 'aberto'
                      CHECK (status IN ('aberto', 'em atendimento', 'fechado')),
    data_abertura     TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    data_fechamento   TIMESTAMP   CHECK (data_fechamento >= data_abertura),  -- vazio até fechar
    id_usuario        INTEGER     NOT NULL REFERENCES usuario (id_usuario),
    id_categoria      INTEGER     REFERENCES categoria (id_categoria),       -- vazio até a triagem
    detalhes_tecnicos JSONB       CHECK (jsonb_typeof(detalhes_tecnicos) = 'object')
);

CREATE TABLE chamado_equipamento (               -- N:N chamado-equipamento
    numero_chamado         INTEGER     REFERENCES chamado (numero) ON DELETE CASCADE,
    patrimonio_equipamento VARCHAR(10) REFERENCES equipamento (patrimonio),
    observacao             TEXT,
    PRIMARY KEY (numero_chamado, patrimonio_equipamento)
);

CREATE TABLE chamado_tecnico (                   -- N:N chamado-técnico (um chamado pode ter 2)
    numero_chamado    INTEGER     REFERENCES chamado (numero) ON DELETE CASCADE,
    matricula_tecnico VARCHAR(10) REFERENCES tecnico (matricula),
    data_atendimento  DATE        NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (numero_chamado, matricula_tecnico)
);

CREATE TABLE andamento (
    numero_chamado INTEGER   REFERENCES chamado (numero) ON DELETE CASCADE,
    sequencia      INTEGER,
    data_hora      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    texto          TEXT      NOT NULL,
    PRIMARY KEY (numero_chamado, sequencia)
);

CREATE TABLE chamado_vetor (                     -- BD12: um vetor (pgvector) por chamado
    numero_chamado INTEGER    PRIMARY KEY REFERENCES chamado (numero) ON DELETE CASCADE,
    embedding      vector(32) NOT NULL
);
