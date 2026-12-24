-- Confere a carga do 06_popular.sql: quantas linhas cada tabela tem.
-- Só lê (SELECT): pode rodar quantas vezes quiser. Esperado no banco do livro:
-- 15 usuários, 8 técnicos, 7 categorias, 3 prioridades, 13 equipamentos, 10 telefones,
-- 80 chamados, 82 atendimentos, 26 equipamentos em chamados, 28 andamentos.
SELECT 'usuario' AS tabela, count(*) AS linhas FROM usuario
UNION ALL SELECT 'tecnico', count(*) FROM tecnico
UNION ALL SELECT 'categoria', count(*) FROM categoria
UNION ALL SELECT 'prioridade', count(*) FROM prioridade
UNION ALL SELECT 'equipamento', count(*) FROM equipamento
UNION ALL SELECT 'telefone_usuario', count(*) FROM telefone_usuario
UNION ALL SELECT 'chamado', count(*) FROM chamado
UNION ALL SELECT 'chamado_tecnico', count(*) FROM chamado_tecnico
UNION ALL SELECT 'chamado_equipamento', count(*) FROM chamado_equipamento
UNION ALL SELECT 'andamento', count(*) FROM andamento;
