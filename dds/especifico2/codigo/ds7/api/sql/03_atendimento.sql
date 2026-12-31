-- Quem atende, quantas vezes a linha mudou e o código que impede chamado repetido.
ALTER TABLE v2.chamado
    ADD COLUMN atendido_por INTEGER REFERENCES v2.conta (id),
    ADD COLUMN versao INTEGER NOT NULL DEFAULT 0,
    ADD COLUMN codigo UUID UNIQUE;
