-- Quem usa o sistema. A coluna senha nunca guarda a senha, só o embaralhado dela.
CREATE TABLE v2.conta (
    id      INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    usuario TEXT NOT NULL UNIQUE CHECK (usuario = lower(usuario)),
    nome    TEXT NOT NULL,
    senha   TEXT NOT NULL CHECK (senha LIKE '{bcrypt}%'),
    papel   TEXT NOT NULL CHECK (papel IN ('SOLICITANTE', 'TECNICO'))
);

-- Os chamados antigos ficam sem dono: ninguém sabe quem abriu.
ALTER TABLE v2.chamado ADD COLUMN aberto_por INTEGER REFERENCES v2.conta (id);
