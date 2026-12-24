-- Capítulo BD7, passos 1 a 3: juntar tabelas (JOIN).
-- Rode no banco do livro (depois do 06_popular.sql). Nada aqui muda o banco: só SELECT.
-- Rode uma consulta de cada vez (Ctrl+Enter no DBeaver), na ordem do texto.

-- 1.1 O problema: o chamado só guarda o número do usuário.
SELECT numero, descricao, id_usuario FROM chamado WHERE status = 'aberto' ORDER BY numero;

-- 1.2 INNER JOIN: cada chamado aberto com o nome de quem abriu.
SELECT c.numero, c.descricao, u.nome
FROM chamado c
JOIN usuario u ON c.id_usuario = u.id_usuario
WHERE c.status = 'aberto'
ORDER BY c.numero;

-- 1.3 ERRO DE PROPÓSITO: juntar sem a regra do ON (todo chamado com todo usuário).
SELECT count(*) AS linhas FROM chamado, usuario;

-- 1.4 INNER JOIN com categoria: só passa quem tem par (os 3 sem categoria somem).
SELECT count(*) AS com_categoria
FROM chamado c
JOIN categoria cat ON c.id_categoria = cat.id_categoria;

-- 2.1 Três tabelas: chamado -> chamado_tecnico -> tecnico (chamados em atendimento).
SELECT c.numero, c.descricao, t.nome AS tecnico
FROM chamado c
JOIN chamado_tecnico ct ON ct.numero_chamado = c.numero
JOIN tecnico t ON t.matricula = ct.matricula_tecnico
WHERE c.status = 'em atendimento'
ORDER BY c.numero;

-- 2.2 ERRO DE PROPÓSITO: "nome" existe em usuario e em tecnico.
SELECT c.numero, nome
FROM chamado c
JOIN usuario u ON c.id_usuario = u.id_usuario
JOIN chamado_tecnico ct ON ct.numero_chamado = c.numero
JOIN tecnico t ON t.matricula = ct.matricula_tecnico
WHERE c.numero = 4;

-- 2.3 Quatro tabelas: quem abriu e quem atendeu, com apelido em toda coluna.
SELECT c.numero, u.nome AS usuario, t.nome AS tecnico, ct.data_atendimento
FROM chamado c
JOIN usuario u ON c.id_usuario = u.id_usuario
JOIN chamado_tecnico ct ON ct.numero_chamado = c.numero
JOIN tecnico t ON t.matricula = ct.matricula_tecnico
WHERE c.numero IN (4, 12, 19)
ORDER BY c.numero, t.nome;

-- 2.4 Quantas linhas a junção chamado + chamado_tecnico devolve? (80 chamados...)
SELECT count(*) AS linhas FROM chamado c JOIN chamado_tecnico ct ON ct.numero_chamado = c.numero;

-- 2.5 A fila do BD6 agora pela urgência: o prazo vem da tabela prioridade.
SELECT c.numero, c.descricao, c.nivel_prioridade, p.prazo
FROM chamado c
JOIN prioridade p ON p.nivel = c.nivel_prioridade
WHERE c.status = 'aberto'
ORDER BY p.prazo, c.data_abertura;

-- 3.1 LEFT JOIN: todos os técnicos, com ou sem atendimento.
SELECT t.nome, ct.numero_chamado
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
WHERE t.matricula IN ('T-035', 'T-039')
ORDER BY t.nome, ct.numero_chamado;

-- 3.2 Quem ficou sem par: o técnico que ainda não atendeu ninguém.
SELECT t.matricula, t.nome
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
WHERE ct.numero_chamado IS NULL;

-- 3.3 Os chamados sem técnico (a fila que ninguém pegou).
SELECT c.numero, c.descricao, c.status
FROM chamado c
LEFT JOIN chamado_tecnico ct ON ct.numero_chamado = c.numero
WHERE ct.matricula_tecnico IS NULL
ORDER BY c.numero;

-- 3.4 ERRO DE PROPÓSITO: INNER JOIN no lugar do LEFT (o vazio nunca aparece).
SELECT t.matricula, t.nome
FROM tecnico t
JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
WHERE ct.numero_chamado IS NULL;

-- 3.5 Os chamados abertos com o nome da categoria, e os sem categoria também.
SELECT c.numero, c.descricao, cat.nome AS categoria
FROM chamado c
LEFT JOIN categoria cat ON cat.id_categoria = c.id_categoria
WHERE c.status = 'aberto'
ORDER BY c.numero;

-- 3.6 ARMADILHA: filtro da tabela da direita no WHERE desfaz o LEFT JOIN.
--     Pergunta: atendimentos de dezembro de cada técnico, inclusive quem não teve nenhum.
SELECT t.nome, ct.numero_chamado
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
WHERE ct.data_atendimento >= '2026-12-01'
ORDER BY t.nome, ct.numero_chamado;

-- 3.7 O certo: o filtro da direita vai no ON.
SELECT t.nome, ct.numero_chamado
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
                            AND ct.data_atendimento >= '2026-12-01'
ORDER BY t.nome, ct.numero_chamado;
