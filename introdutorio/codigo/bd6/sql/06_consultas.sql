-- Passos 5, 6 e 7 do BD6: as consultas do capítulo, na ordem do texto.
-- SELECT só lê: rode à vontade, nada muda. Antes, rode o 06_popular.sql (banco do livro).
-- Rode UMA DE CADA VEZ (Ctrl+Enter com o cursor dentro da consulta).

-- Passo 5. SELECT: o que mostrar
-- 5.1 tudo de uma tabela
SELECT * FROM tecnico;
-- 5.2 só as colunas que interessam, na ordem que você quiser
SELECT nome, setor FROM usuario;
-- 5.3 conta e apelido (AS): o prazo em minutos
SELECT nivel, prazo, prazo * 60 AS prazo_min FROM prioridade;
-- 5.4 DISTINCT: cada sala uma vez só
SELECT DISTINCT sala FROM chamado ORDER BY sala;

-- Passo 6. WHERE: quais linhas
-- 6.1 igual
SELECT numero, descricao, sala FROM chamado WHERE status = 'aberto';
-- 6.2 diferente
SELECT count(*) AS nao_fechados FROM chamado WHERE status <> 'fechado';
-- 6.3 faixa de números (com as pontas)
SELECT numero, descricao FROM chamado WHERE numero BETWEEN 10 AND 13;
-- 6.4 lista
SELECT numero, sala, status FROM chamado
WHERE sala IN ('204', 'Lab 3') AND status = 'aberto';
-- 6.5 pedaço de texto: LIKE diferencia maiúscula, ILIKE não
SELECT numero, descricao FROM chamado WHERE descricao LIKE '%projetor%';
SELECT numero, descricao FROM chamado WHERE descricao ILIKE '%projetor%';
-- 6.6 o vazio: = NULL não acha nada; IS NULL acha
SELECT count(*) AS com_igual FROM chamado WHERE id_categoria = NULL;
SELECT numero, descricao FROM chamado WHERE id_categoria IS NULL;
-- 6.7 a armadilha do diferente com vazio
SELECT count(*) AS diferente_de_2 FROM chamado WHERE id_categoria <> 2;
-- 6.8 AND antes de OR: sem e com parênteses
SELECT numero, status, nivel_prioridade FROM chamado
WHERE status = 'aberto' OR status = 'em atendimento' AND nivel_prioridade = 'alta';
SELECT numero, status, nivel_prioridade FROM chamado
WHERE (status = 'aberto' OR status = 'em atendimento') AND nivel_prioridade = 'alta';
-- 6.9 NOT
SELECT count(*) AS fora_das_salas FROM chamado WHERE sala NOT IN ('204', 'Lab 3');

-- Passo 7. ORDER BY, LIMIT, OFFSET e datas
-- 7.1 a fila: não fechados, do mais antigo para o mais novo, só os 5 primeiros
SELECT numero, descricao, data_abertura FROM chamado
WHERE status <> 'fechado'
ORDER BY data_abertura
LIMIT 5;
-- 7.2 duas colunas no ORDER BY: a segunda desempata
SELECT numero, nivel_prioridade, data_abertura FROM chamado
WHERE status = 'aberto'
ORDER BY nivel_prioridade, data_abertura;
-- 7.3 o vazio no ORDER BY: por último no ASC, primeiro no DESC
SELECT numero, id_categoria FROM chamado
WHERE status = 'aberto'
ORDER BY id_categoria DESC, numero;
-- 7.4 página 2, de 10 em 10
SELECT numero, descricao FROM chamado ORDER BY numero LIMIT 10 OFFSET 10;
-- 7.5 a armadilha da data com hora
SELECT count(*) AS igual FROM chamado WHERE data_abertura = '2026-12-07';
SELECT numero, data_abertura FROM chamado WHERE data_abertura::date = '2026-12-07';
SELECT count(*) AS com_between FROM chamado
WHERE data_abertura BETWEEN '2026-12-01' AND '2026-12-07';
SELECT count(*) AS meio_aberto FROM chamado
WHERE data_abertura >= '2026-12-01' AND data_abertura < '2026-12-08';
-- 7.6 o relógio do banco
SELECT CURRENT_DATE, CURRENT_TIMESTAMP, CURRENT_DATE - INTERVAL '7 days' AS semana_passada;
-- 7.7 esquecidos: não fechados abertos há mais de 7 dias
SELECT numero, descricao, CURRENT_DATE - data_abertura::date AS dias FROM chamado
WHERE status <> 'fechado' AND data_abertura < CURRENT_DATE - INTERVAL '7 days'
ORDER BY data_abertura;
-- 7.8 quanto tempo levou: data menos data
SELECT numero, data_fechamento - data_abertura AS tempo FROM chamado
WHERE status = 'fechado'
ORDER BY tempo DESC
LIMIT 3;
-- 7.9 retomada do JSONB (BD5): o detalhe técnico do chamado
SELECT numero, detalhes_tecnicos ->> 'versao' AS versao, detalhes_tecnicos ->> 'mensagem_erro' AS erro
FROM chamado
WHERE detalhes_tecnicos ->> 'sistema' = 'Diário de classe'
ORDER BY numero;
