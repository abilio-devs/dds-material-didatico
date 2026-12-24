-- Antes de criar uma regra, procure quem já a quebra. Rode uma consulta de cada vez.
-- Cada consulta mostra as linhas que impediriam o ALTER TABLE ... ADD CONSTRAINT.
-- (SELECT com WHERE é do BD6, e GROUP BY é do BD7: aqui elas vêm prontas.)

-- 1. Prazo que não é positivo (vai quebrar o CHECK prazo > 0)
SELECT nivel, prazo FROM prioridade WHERE prazo <= 0;

-- 2. Status fora da lista combinada (vai quebrar o CHECK do status)
SELECT numero, status FROM chamado
WHERE status NOT IN ('aberto', 'em atendimento', 'fechado');

-- 3. E-mail repetido (vai quebrar o UNIQUE do e-mail)
SELECT email, count(*) AS vezes FROM usuario GROUP BY email HAVING count(*) > 1;

-- 4. Categoria fora do padrão: com maiúscula ou espaço sobrando (vai quebrar o CHECK)
SELECT id_categoria, nome FROM categoria WHERE nome <> lower(btrim(nome));
