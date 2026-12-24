-- Corrige os quatro problemas que o 05_procurar_problemas.sql encontrou.
-- UPDATE e DELETE são do BD6: aqui vêm prontos. Leia o comentário antes de cada um.
BEGIN;

-- 1. O prazo da baixa é 120 horas, positivo.
UPDATE prioridade SET prazo = 120 WHERE nivel = 'baixa';

-- 2. "resolvido" não está na lista: a equipe combinou "fechado".
UPDATE chamado SET status = 'fechado' WHERE status = 'resolvido';

-- 3. O Caio foi cadastrado duas vezes. O cadastro 7 não tem chamado nem telefone: pode sair.
DELETE FROM usuario WHERE id_usuario = 7;

-- 4. "Rede" (7) e "rede" (2) são a mesma categoria. Primeiro o chamado que usava a 7
--    passa a usar a 2; depois a 7 pode sair (a FK não deixaria apagar antes).
UPDATE chamado SET id_categoria = 2 WHERE id_categoria = 7;
DELETE FROM categoria WHERE id_categoria = 7;

COMMIT;
