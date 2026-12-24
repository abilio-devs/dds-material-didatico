-- Busca por semelhança no help desk (capítulo BD12): a extensão pgvector e a tabela dos vetores.
-- Rode inteiro, conectado como o dono do banco (no Neon, neondb_owner), DEPOIS do 06_popular.sql.
-- Pode rodar de novo: o IF NOT EXISTS pula o que já existe.
-- Depois, ponha os vetores na tabela: \copy (psql), Importar dados no DBeaver ou o
-- 12_popular_vetores.sql (os mesmos 80 vetores, em INSERT).

-- 1. A extensão: ensina ao PostgreSQL o tipo vector e os operadores de distância.
--    Uma vez por banco. No Neon, já vem instalada no servidor: só falta "ligar".
CREATE EXTENSION IF NOT EXISTS vector;

-- 2. Um vetor por chamado. Tabela à parte (e não uma coluna nova em chamado):
--    o vetor depende do MÉTODO que o gerou; trocou o método, apaga e carrega de novo,
--    sem mexer no chamado. A PK é a própria FK (1:1), com o sufixo da tabela de origem.
CREATE TABLE IF NOT EXISTS chamado_vetor (
    numero_chamado INTEGER     PRIMARY KEY
                   REFERENCES chamado (numero) ON DELETE CASCADE,
    embedding      vector(32)  NOT NULL      -- 32 números: o tamanho do vetor do livro
);

-- 3. O índice HNSW (o "índice de vizinhos aproximados"). Com 80 linhas ele não faz falta
--    (o banco compara com todos num piscar), mas é o que se usa com milhares ou milhões.
--    vector_cosine_ops: o índice serve para o operador <=> (distância do cosseno).
CREATE INDEX IF NOT EXISTS ix_chamado_vetor_embedding
    ON chamado_vetor USING hnsw (embedding vector_cosine_ops);
