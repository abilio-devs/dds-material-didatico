-- O papel novo, a conta que pode ser desativada e o código que vale por pessoa.
ALTER TABLE v2.conta
    DROP CONSTRAINT conta_papel_check,
    ADD CONSTRAINT conta_papel_check CHECK (papel IN ('SOLICITANTE', 'TECNICO', 'COORDENACAO')),
    ADD COLUMN ativa BOOLEAN NOT NULL DEFAULT TRUE;

ALTER TABLE v2.chamado
    DROP CONSTRAINT chamado_codigo_key,
    ADD CONSTRAINT chamado_codigo_por_pessoa UNIQUE (aberto_por, codigo);
