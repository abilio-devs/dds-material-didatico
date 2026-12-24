-- Passo 4 do BD6: UPDATE e DELETE, sempre com WHERE, e o treino do desastre com BEGIN/ROLLBACK.
-- Antes: 06_popular.sql (o banco do livro). Rode UM COMANDO DE CADA VEZ e leia a resposta.
-- No fim, rode o 06_popular.sql de novo: o banco volta a ser o do livro para o Passo 5.

-- 1. Olhe antes de mudar: o SELECT com o MESMO WHERE mostra quem vai mudar.
SELECT numero, status, data_fechamento FROM chamado WHERE numero = 74;
UPDATE chamado SET status = 'em atendimento' WHERE numero = 74;
SELECT numero, status, data_fechamento FROM chamado WHERE numero = 74;

-- 2. Fechar um chamado: duas colunas no mesmo SET, e o RETURNING mostra o resultado.
UPDATE chamado
SET status = 'fechado', data_fechamento = '2026-12-21 10:30'
WHERE numero = 78
RETURNING numero, status, data_abertura, data_fechamento;

-- ERRO DE PROPÓSITO: fechar antes de abrir (o CHECK do BD5 protege o UPDATE também).
UPDATE chamado SET status = 'fechado', data_fechamento = '2026-12-01 10:00' WHERE numero = 70;
-- ERRO DE PROPÓSITO: status fora da lista.
UPDATE chamado SET status = 'Fechado' WHERE numero = 70;

-- 3. O treino do desastre: dentro de BEGIN ... ROLLBACK, nada fica valendo.
BEGIN;
UPDATE chamado SET status = 'fechado';                -- esqueceu o WHERE
SELECT count(*) AS fechados FROM chamado WHERE status = 'fechado';
ROLLBACK;
SELECT count(*) AS fechados FROM chamado WHERE status = 'fechado';

-- 4. UPDATE que muda várias linhas DE PROPÓSITO (ensaio, desfeito no fim).
BEGIN;
SELECT id_usuario, nome, setor FROM usuario WHERE setor = 'Professores';
UPDATE usuario SET setor = 'Docentes' WHERE setor = 'Professores';
ROLLBACK;

-- 5. DELETE: entra e sai um usuário de teste.
INSERT INTO usuario (nome, email) VALUES ('Teste', 'teste@example.com') RETURNING id_usuario;
SELECT id_usuario, nome, email FROM usuario WHERE nome = 'Teste';
DELETE FROM usuario WHERE nome = 'Teste';

-- ERRO DE PROPÓSITO: usuário com chamado não sai (RESTRICT do BD5).
DELETE FROM usuario WHERE id_usuario = 7;

-- 6. Apagar um chamado leva junto o que é parte dele (CASCADE do BD5). Ensaio, desfeito.
BEGIN;
DELETE FROM chamado WHERE numero = 69 RETURNING numero, descricao;
SELECT count(*) AS andamentos_do_69 FROM andamento WHERE numero_chamado = 69;
ROLLBACK;
SELECT count(*) AS andamentos_do_69 FROM andamento WHERE numero_chamado = 69;
