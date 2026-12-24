-- Lista de prática do BD8: as suas respostas (exercícios conferidos pelo programa).
-- Escreva UM comando embaixo de cada marcador "-- exercício N" (não apague os marcadores).
-- Teste cada comando no DBeaver e, quando quiser, confira tudo de uma vez:
--     python conferir_consultas.py respostas.sql
-- ou só um exercício:
--     python conferir_consultas.py respostas.sql --so 5
-- O conferidor monta o banco do livro (com as views do 08_views.sql) num rascunho e desfaz
-- tudo no fim: o seu banco não muda. Nos exercícios de view, ele roda o seu CREATE VIEW no
-- rascunho e consulta a view criada.
-- Os exercícios 7 a 10 (permissões) vão no arquivo permissoes_lista.sql e se conferem com
--     python conferir_permissoes.py
-- Os enunciados completos estão no livro (Lista de prática do capítulo BD8).

-- exercício 1
-- Da vw_fila_abertos: número, descrição e limite dos chamados de prioridade alta, pelo limite.

-- exercício 2
-- View vw_chamados_por_status: status, quantos chamados e a porcentagem (uma casa).

-- exercício 3
-- Da vw_usuario_publico: setor e quantas pessoas há em cada setor, do maior para o menor;
-- no empate, pelo setor.

-- exercício 4
-- View vw_chamados_por_categoria: o relatório por categoria do BD7 (R4), com nome.

-- exercício 5
-- CREATE OR REPLACE da vw_fila_abertos, com a coluna categoria no fim.

-- exercício 6
-- View vw_chamados_para_analise: os 80 chamados sem nenhum dado de pessoa.

-- exercício 12
-- View vw_movimento_por_setor: setor, chamados e pessoas, só setores com 3 pessoas ou mais.

-- exercício 13
-- Número, sala e data de fechamento dos chamados fechados há mais de 90 dias, do mais antigo
-- para o mais recente; no empate, pelo número.
