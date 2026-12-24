-- Relatório de chamados do help desk (capítulo BD7): a entrega do capítulo.
-- Rode inteiro no banco do livro (Alt+X no DBeaver). Só SELECT: nada muda no banco.
-- Cada consulta responde a uma pergunta da coordenação, escrita no comentário.

-- R1. Por técnico: quantos atendimentos, quantos ainda em andamento e o tempo médio
--     (em horas) dos que ele já fechou. Quem não atendeu ninguém aparece com zero.
SELECT t.nome AS tecnico,
       count(c.numero) AS atendimentos,
       count(c.numero) FILTER (WHERE c.status = 'em atendimento') AS em_andamento,
       round(avg(extract(epoch FROM c.data_fechamento - c.data_abertura) / 3600), 1) AS horas_media
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
LEFT JOIN chamado c ON c.numero = ct.numero_chamado
GROUP BY t.matricula, t.nome
ORDER BY atendimentos DESC, t.nome;

-- R2. Por status: quantos chamados em cada status, e a porcentagem do total.
SELECT status,
       count(*) AS chamados,
       round(100.0 * count(*) / (SELECT count(*) FROM chamado), 1) AS porcentagem
FROM chamado
GROUP BY status
ORDER BY chamados DESC;

-- R3. Por mês: quantos chamados chegaram, quantos desses já fecharam e o tempo médio (horas).
SELECT to_char(data_abertura, 'YYYY-MM') AS mes,
       count(*) AS chegaram,
       count(data_fechamento) AS fechados,
       round(avg(extract(epoch FROM data_fechamento - data_abertura) / 3600), 1) AS horas_media
FROM chamado
GROUP BY mes
ORDER BY mes;

-- R4. Por categoria: chamados fechados e tempo médio (horas), do mais demorado ao mais rápido.
--     Os chamados sem categoria entram como "(sem triagem)".
SELECT coalesce(cat.nome, '(sem triagem)') AS categoria,
       count(*) AS chamados,
       count(c.data_fechamento) AS fechados,
       round(avg(extract(epoch FROM c.data_fechamento - c.data_abertura) / 3600), 1) AS horas_media
FROM chamado c
LEFT JOIN categoria cat ON cat.id_categoria = c.id_categoria
GROUP BY cat.nome
ORDER BY horas_media DESC NULLS LAST;
