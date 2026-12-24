-- Consultas do Passo 4 do capítulo BD12: chamados parecidos com o pgvector.
-- Rode uma de cada vez (no DBeaver: Ctrl+Enter com o cursor na consulta).
-- <=> é a distância do cosseno: 0 = mesma direção; quanto maior, mais diferente (vai até 2).

-- 4.1 Os vetores chegaram? (80 linhas, 32 números em cada)
SELECT count(*) AS vetores, min(vector_dims(embedding)) AS dimensoes
FROM chamado_vetor;

-- 4.2 Os 5 chamados mais parecidos com o 44 (o próprio 44 fica de fora)
SELECT c.numero, c.descricao, c.status,
       round((v.embedding <=> alvo.embedding)::numeric, 3) AS distancia
FROM chamado_vetor v
JOIN chamado c ON c.numero = v.numero_chamado
CROSS JOIN (SELECT embedding FROM chamado_vetor WHERE numero_chamado = 44) AS alvo
WHERE v.numero_chamado <> 44
ORDER BY v.embedding <=> alvo.embedding
LIMIT 5;

-- 4.3 Distância e semelhança (1 - distância) do chamado 1 com alguns outros
SELECT v.numero_chamado, c.descricao,
       round((v.embedding <=> um.embedding)::numeric, 3)     AS distancia,
       round((1 - (v.embedding <=> um.embedding))::numeric, 3) AS semelhanca
FROM chamado_vetor v
JOIN chamado c ON c.numero = v.numero_chamado
CROSS JOIN (SELECT embedding FROM chamado_vetor WHERE numero_chamado = 1) AS um
WHERE v.numero_chamado IN (80, 12, 70, 9)
ORDER BY distancia;

-- 4.4 Possíveis chamados repetidos: pares quase iguais (distância abaixo de 0,02).
--     a.numero < b.numero: cada par aparece uma vez só (e ninguém se compara consigo).
SELECT a.numero_chamado AS chamado_a, b.numero_chamado AS chamado_b,
       round((a.embedding <=> b.embedding)::numeric, 3) AS distancia
FROM chamado_vetor a
JOIN chamado_vetor b ON a.numero_chamado < b.numero_chamado
WHERE a.embedding <=> b.embedding < 0.02
ORDER BY distancia, chamado_a;

-- 4.5 Triagem: para cada chamado SEM categoria, a categoria do chamado mais parecido
--     que já tem categoria. O LATERAL roda a subconsulta uma vez para cada chamado.
SELECT c.numero, c.descricao, s.numero AS mais_parecido, ca.nome AS categoria_sugerida,
       round(s.distancia::numeric, 3) AS distancia
FROM chamado c
JOIN chamado_vetor v ON v.numero_chamado = c.numero
CROSS JOIN LATERAL (
    SELECT c2.numero, c2.id_categoria, v2.embedding <=> v.embedding AS distancia
    FROM chamado_vetor v2
    JOIN chamado c2 ON c2.numero = v2.numero_chamado
    WHERE c2.id_categoria IS NOT NULL
    ORDER BY v2.embedding <=> v.embedding
    LIMIT 1
) AS s
JOIN categoria ca ON ca.id_categoria = s.id_categoria
WHERE c.id_categoria IS NULL
ORDER BY c.numero;

-- 4.6 O plano: com 80 linhas, o banco compara com todos (Seq Scan) e nem usa o índice.
EXPLAIN
SELECT numero_chamado
FROM chamado_vetor
ORDER BY embedding <=> (SELECT embedding FROM chamado_vetor WHERE numero_chamado = 44)
LIMIT 5;
