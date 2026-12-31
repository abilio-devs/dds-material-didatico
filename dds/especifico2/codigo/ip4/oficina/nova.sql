CREATE TABLE IF NOT EXISTS socio (
    ficha    INTEGER PRIMARY KEY,
    nome     TEXT NOT NULL,
    telefone TEXT,
    entrada  TEXT NOT NULL,
    centavos INTEGER NOT NULL CHECK (centavos >= 0),
    ativo    INTEGER NOT NULL CHECK (ativo IN (0, 1))
);
