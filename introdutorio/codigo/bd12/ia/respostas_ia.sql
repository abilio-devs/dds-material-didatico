-- Três respostas "de IA" para o MESMO pedido (o ia/pedido.txt): escritas para o livro, no estilo
-- das que uma IA costuma devolver, cada uma com os erros mais comuns.
-- Capítulo BD12, Passo 5 e Lista de prática (exercícios 9 e 10).
-- Pedido: tempo médio de atendimento (horas, 1 casa) por categoria, dos chamados
-- FECHADOS que foram ABERTOS em novembro de 2026; colunas categoria, chamados, horas_media;
-- do mais lento para o mais rápido.
-- Confira:  python conferir_consultas.py ia/respostas_ia.sql --esperado esperado_ia.json
-- Corrija cada uma NO LUGAR (embaixo do marcador) e escreva, num comentário -- erro:,
-- o que estava errado e qual item da checklist pegou.

-- exercício ia1
-- Resposta da IA 1 ("Claro! Aqui está a consulta otimizada:")
SELECT c.name AS categoria,
       COUNT(*) AS chamados,
       ROUND(AVG(TIMESTAMPDIFF(HOUR, t.created_at, t.closed_at)), 1) AS horas_media
FROM tickets t
JOIN categories c ON t.category_id = c.id
WHERE t.status = 'closed'
  AND MONTH(t.created_at) = 11
GROUP BY c.name
ORDER BY horas_media DESC;

-- exercício ia2
-- Resposta da IA 2 ("Esta consulta usa os nomes do seu esquema:")
SELECT ca.nome AS categoria,
       count(*) AS chamados,
       round(avg(extract(epoch FROM c.data_fechamento - c.data_abertura) / 3600), 1) AS horas_media
FROM chamado c
JOIN categoria ca ON ca.id = c.id_categoria
WHERE c.status = 'fechado'
  AND c.data_abertura BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY ca.nome
ORDER BY horas_media DESC;

-- exercício ia3
-- Resposta da IA 3 ("Incluí os técnicos para o relatório ficar mais completo:")
SELECT ca.nome AS categoria,
       count(*) AS chamados,
       round(avg(extract(epoch FROM c.data_fechamento - c.data_abertura) / 3600), 1) AS horas_media
FROM chamado c
JOIN categoria ca ON ca.id_categoria = c.id_categoria
JOIN chamado_tecnico ct ON ct.numero_chamado = c.numero
WHERE c.status = 'fechado'
  AND c.data_abertura >= date_trunc('month', CURRENT_DATE - INTERVAL '1 month')
  AND c.data_abertura < date_trunc('month', CURRENT_DATE)
GROUP BY ca.nome
ORDER BY horas_media DESC;

-- exercício ia4
-- A SUA vez (Lista, exercício 11): peça a uma IA (só com o esquema_para_ia.sql) ou escreva
-- à mão: quantos chamados cada técnico atendeu em dezembro de 2026 (pela data_atendimento),
-- com o nome do técnico e a quantidade (colunas tecnico, chamados), do maior para o menor;
-- no empate, pelo nome. Cole a consulta aqui e confira.
