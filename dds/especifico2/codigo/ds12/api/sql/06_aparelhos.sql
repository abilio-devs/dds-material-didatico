-- Quem não é gente e também abre chamado. A chave nunca é guardada, só o resumo dela.
CREATE TABLE v2.aparelho (
    id    INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome  TEXT NOT NULL UNIQUE,
    sala  TEXT NOT NULL,
    chave TEXT NOT NULL UNIQUE CHECK (length(chave) = 64),
    ativo BOOLEAN NOT NULL DEFAULT TRUE
);

ALTER TABLE v2.chamado ADD COLUMN aparelho INTEGER REFERENCES v2.aparelho (id);

-- Um aparelho tem no máximo um chamado em andamento. Quem garante é o banco.
CREATE UNIQUE INDEX um_por_aparelho ON v2.chamado (aparelho)
    WHERE situacao IN ('ABERTO', 'EM_ATENDIMENTO');
