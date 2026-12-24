-- As regras CHECK, UNIQUE e FK do esquema public, como o banco descreve (catálogo pg_constraint).
-- Para quem está sem Python (no DBeaver ou no SQL Editor do Neon, pelo celular).
-- tipo: c = CHECK, u = UNIQUE, f = FK. A coluna definicao mostra a regra e o ON DELETE.
SELECT c.relname AS tabela,
       con.conname AS regra,
       CASE con.contype WHEN 'c' THEN 'CHECK' WHEN 'u' THEN 'UNIQUE' ELSE 'FK' END AS tipo,
       pg_get_constraintdef(con.oid) AS definicao
FROM pg_constraint AS con
JOIN pg_class AS c ON c.oid = con.conrelid
JOIN pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname = 'public' AND con.contype IN ('c', 'u', 'f')
ORDER BY c.relname, tipo, con.conname;
