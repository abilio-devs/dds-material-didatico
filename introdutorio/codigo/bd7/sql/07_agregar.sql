-- Capítulo BD7, passos 4 e 5: contar, somar, tirar média, agrupar (GROUP BY, HAVING),
-- relatórios por mês, tempo de atendimento e subconsultas.
-- Rode no banco do livro (depois do 06_popular.sql). Só SELECT: nada muda.

-- 4.1 As funções de agregação: muitas linhas viram um valor.
SELECT count(*) AS chamados,
       count(id_categoria) AS com_categoria,
       count(data_fechamento) AS fechados,
       count(DISTINCT sala) AS salas
FROM chamado;

-- 4.2 MIN e MAX em datas; SUM e AVG em números.
SELECT min(data_abertura) AS primeiro, max(data_abertura) AS ultimo FROM chamado;
SELECT sum(prazo) AS soma, avg(prazo) AS media, round(avg(prazo), 1) AS media_1_casa FROM prioridade;

-- 4.3 GROUP BY: um número por grupo (quantos chamados em cada status).
SELECT status, count(*) AS total
FROM chamado
GROUP BY status
ORDER BY total DESC;

-- 4.4 ERRO DE PROPÓSITO: coluna no SELECT que não está no GROUP BY nem numa função.
SELECT status, nivel_prioridade, count(*) FROM chamado GROUP BY status;

-- 4.5 Agrupar por duas colunas: status e prioridade.
SELECT status, nivel_prioridade, count(*) AS total
FROM chamado
GROUP BY status, nivel_prioridade
ORDER BY status, nivel_prioridade;

-- 4.6 O relatório por técnico (JOIN + GROUP BY), com quem tem zero.
SELECT t.nome, count(ct.numero_chamado) AS atendimentos
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
GROUP BY t.matricula, t.nome
ORDER BY atendimentos DESC, t.nome;

-- 4.7 ARMADILHA: count(*) no LEFT JOIN conta a linha do vazio.
SELECT t.nome, count(*) AS errado, count(ct.numero_chamado) AS certo
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
WHERE t.matricula IN ('T-035', 'T-039')
GROUP BY t.matricula, t.nome
ORDER BY t.nome;

-- 4.8 Quantos chamados tiveram técnico: linhas da junção x chamados diferentes.
SELECT count(*) AS linhas, count(DISTINCT ct.numero_chamado) AS chamados
FROM chamado_tecnico ct;

-- 4.9 ERRO DE PROPÓSITO: função de agregação no WHERE.
SELECT id_usuario, count(*) FROM chamado WHERE count(*) >= 8 GROUP BY id_usuario;

-- 4.10 HAVING: o filtro dos grupos (usuários com 8 chamados ou mais).
SELECT u.nome, count(*) AS chamados
FROM chamado c
JOIN usuario u ON c.id_usuario = u.id_usuario
GROUP BY u.id_usuario, u.nome
HAVING count(*) >= 8
ORDER BY chamados DESC, u.nome;

-- 4.11 WHERE e HAVING juntos: técnicos com 3 ou mais atendimentos em chamados de prioridade alta.
SELECT t.nome, count(*) AS altas
FROM tecnico t
JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
JOIN chamado c ON c.numero = ct.numero_chamado
WHERE c.nivel_prioridade = 'alta'
GROUP BY t.matricula, t.nome
HAVING count(*) >= 3
ORDER BY altas DESC, t.nome;

-- 5.1 Chamados por mês: date_trunc corta a data no começo do mês.
SELECT date_trunc('month', data_abertura) AS mes, count(*) AS chamados
FROM chamado
GROUP BY mes
ORDER BY mes;

-- 5.2 O mesmo, com o mês escrito como texto (to_char).
SELECT to_char(data_abertura, 'YYYY-MM') AS mes, count(*) AS chamados
FROM chamado
GROUP BY mes
ORDER BY mes;

-- 5.3 Tempo médio de atendimento (só fechados): data menos data, e a média.
SELECT count(*) AS fechados,
       avg(data_fechamento - data_abertura) AS tempo_medio,
       min(data_fechamento - data_abertura) AS mais_rapido,
       max(data_fechamento - data_abertura) AS mais_lento
FROM chamado
WHERE status = 'fechado';

-- 5.4 Tempo médio em horas, por categoria (extract(epoch ...) dá segundos).
SELECT cat.nome AS categoria,
       count(*) AS fechados,
       round(avg(extract(epoch FROM c.data_fechamento - c.data_abertura) / 3600), 1) AS horas
FROM chamado c
JOIN categoria cat ON cat.id_categoria = c.id_categoria
WHERE c.status = 'fechado'
GROUP BY cat.nome
ORDER BY horas DESC;

-- 5.5 Dentro do prazo? O prazo (em horas) vem da prioridade.
SELECT c.nivel_prioridade, p.prazo,
       count(*) AS fechados,
       count(*) FILTER (WHERE c.data_fechamento - c.data_abertura > p.prazo * INTERVAL '1 hour') AS atrasados
FROM chamado c
JOIN prioridade p ON p.nivel = c.nivel_prioridade
WHERE c.status = 'fechado'
GROUP BY c.nivel_prioridade, p.prazo
ORDER BY p.prazo;

-- 5.6 Subconsulta escalar: os chamados que levaram mais que a média.
SELECT avg(data_fechamento - data_abertura) FROM chamado WHERE status = 'fechado';
SELECT count(*) AS acima_da_media
FROM chamado
WHERE data_fechamento - data_abertura >
      (SELECT avg(data_fechamento - data_abertura) FROM chamado WHERE status = 'fechado');

-- 5.7 Subconsulta com IN: quem tem chamado aberto.
SELECT nome
FROM usuario
WHERE id_usuario IN (SELECT id_usuario FROM chamado WHERE status = 'aberto')
ORDER BY nome;

-- 5.8 ERRO DE PROPÓSITO: = com uma subconsulta que devolve várias linhas.
SELECT nome FROM usuario
WHERE id_usuario = (SELECT id_usuario FROM chamado WHERE status = 'aberto');

-- 5.9 O chamado mais antigo ainda não fechado (subconsulta escalar com MIN).
SELECT numero, descricao, data_abertura
FROM chamado
WHERE data_abertura = (SELECT min(data_abertura) FROM chamado WHERE status <> 'fechado');
