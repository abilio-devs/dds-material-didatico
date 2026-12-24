-- Prova do ON DELETE. Rode DEPOIS do 05_restricoes.sql, UM COMANDO DE CADA VEZ.
-- DELETE apaga LINHAS (é do BD6: vem pronto); DROP TABLE apaga a tabela inteira.

-- 1. Quantos telefones, andamentos e atendimentos existem agora?
SELECT (SELECT count(*) FROM telefone_usuario) AS telefones,
       (SELECT count(*) FROM andamento)        AS andamentos,
       (SELECT count(*) FROM chamado_tecnico)  AS atendimentos;

-- 2. A Marta (5) abriu o chamado 5: RESTRICT. O banco recusa apagar.
DELETE FROM usuario WHERE id_usuario = 5;

-- 3. A Lia (6) não abriu chamado e tem um telefone: ela sai, e o telefone sai junto (CASCADE).
DELETE FROM usuario WHERE id_usuario = 6;

-- 4. O chamado 6 foi aberto em dobro (é o mesmo problema do 2). Ele sai e leva junto
--    o andamento, o atendimento e o equipamento ligados a ele (CASCADE nos três).
DELETE FROM chamado WHERE numero = 6;

-- 5. Conte de novo: um telefone, um andamento e um atendimento a menos.
SELECT (SELECT count(*) FROM telefone_usuario) AS telefones,
       (SELECT count(*) FROM andamento)        AS andamentos,
       (SELECT count(*) FROM chamado_tecnico)  AS atendimentos;

-- 6. O projetor PAT-0350 aparece no chamado 2. A FK de chamado_equipamento para equipamento
--    ficou como o BD4 criou (sem ON DELETE = NO ACTION): o banco recusa.
DELETE FROM equipamento WHERE patrimonio = 'PAT-0350';

-- Fim: para voltar ao começo, rode 04_apagar_tabelas, 04_criar_tabelas, 05_dados_exemplo,
-- 05_corrigir_dados, 05_restricoes e 05_jsonb_detalhes, nessa ordem.
