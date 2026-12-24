-- Consultas prontas do capítulo BD1. Copie uma linha de cada vez para o sql.py.
-- Você só roda e troca um valor. SELECT e WHERE de verdade: capítulo BD6.

-- Todos os chamados
SELECT * FROM chamado;

-- Quantos chamados há no banco
SELECT COUNT(*) FROM chamado;

-- Os chamados de uma prioridade (troque 'alta' por 'média' ou 'baixa')
SELECT numero, descricao, sala FROM chamado WHERE prioridade = 'alta';

-- Os chamados de uma sala (troque 'Lab 3')
SELECT numero, descricao FROM chamado WHERE sala = 'Lab 3';

-- Cada jeito diferente de escrever a sala, uma vez só
SELECT DISTINCT sala FROM chamado ORDER BY sala;

-- Quantos chamados há em cada prioridade (GROUP BY: capítulo BD7)
SELECT prioridade, COUNT(*) FROM chamado GROUP BY prioridade;

-- Tentar gravar um chamado (INSERT: capítulo BD6)
INSERT INTO chamado VALUES (30, 'Teste do banco', '204', 'urgente', 2);
INSERT INTO chamado VALUES (30, 'Teste do banco', '204', 'alta', 2);

-- Dois técnicos ao mesmo tempo (Lista de prática, exercício 11)
BEGIN;
UPDATE chamado SET prioridade = 'alta' WHERE numero = 3;
COMMIT;
UPDATE chamado SET sala = '204' WHERE numero = 6;
