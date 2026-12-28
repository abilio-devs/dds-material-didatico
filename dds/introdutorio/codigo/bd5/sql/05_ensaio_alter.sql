-- Ensaio do ALTER TABLE na tabela tecnico. Rode UM COMANDO DE CADA VEZ (Ctrl+Enter).
-- Ao final, a tabela volta a ser como era: nada deste arquivo vai para a migração.

-- 1. ADD COLUMN: quem já existia ganha a coluna vazia (NULL). Ninguém some.
ALTER TABLE tecnico ADD COLUMN telefone VARCHAR(20);
SELECT * FROM tecnico;

-- 2. RENAME COLUMN: era o ramal da sala dos técnicos, não o celular. Só o nome muda.
ALTER TABLE tecnico RENAME COLUMN telefone TO ramal;

-- 3. Um ramal para a Ana (UPDATE é do BD6: vem pronto).
UPDATE tecnico SET ramal = '2041' WHERE matricula = 'T-011';

-- 4. ALTER COLUMN ... TYPE: diminuir o tamanho. Cabe? O banco confere linha por linha.
ALTER TABLE tecnico ALTER COLUMN ramal TYPE VARCHAR(3);   -- recusado: '2041' tem 4
ALTER TABLE tecnico ALTER COLUMN ramal TYPE VARCHAR(6);   -- aceito

-- 5. Texto para número: o banco não converte sozinho (e ramal é código, não conta).
ALTER TABLE tecnico ALTER COLUMN ramal TYPE INTEGER;      -- recusado, com HINT

-- 6. NOT NULL numa coluna nova, em tabela com dados: quem já existia ficaria vazio.
ALTER TABLE tecnico ADD COLUMN turno VARCHAR(10) NOT NULL;                    -- recusado
ALTER TABLE tecnico ADD COLUMN turno VARCHAR(10) NOT NULL DEFAULT 'manhã';    -- aceito
SELECT matricula, nome, ramal, turno FROM tecnico;

-- 7. DROP COLUMN: a coluna sai COM os dados dela. Sem lixeira.
ALTER TABLE tecnico DROP COLUMN turno;
ALTER TABLE tecnico DROP COLUMN ramal;
SELECT * FROM tecnico;
