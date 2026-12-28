-- Lista as colunas de todas as tabelas do esquema public: tipo, se aceita vazio,
-- valor padrão e, se for FK, para onde aponta. Compare com o seu modelo físico.
SELECT c.table_name  AS tabela,
       c.column_name AS coluna,
       CASE WHEN c.character_maximum_length IS NOT NULL
            THEN c.data_type || '(' || c.character_maximum_length || ')'
            ELSE c.data_type END AS tipo,
       c.is_nullable AS aceita_vazio,
       CASE WHEN c.is_identity = 'YES' THEN 'identity'
            ELSE coalesce(c.column_default, '') END AS padrao,
       coalesce(fk.aponta_para, '') AS fk_para
FROM information_schema.columns AS c
LEFT JOIN (
    SELECT kcu.table_schema, kcu.table_name, kcu.column_name,
           ccu.table_name || '.' || ccu.column_name AS aponta_para
    FROM information_schema.table_constraints AS tc
    JOIN information_schema.key_column_usage AS kcu
      ON kcu.constraint_name = tc.constraint_name AND kcu.table_schema = tc.table_schema
    JOIN information_schema.constraint_column_usage AS ccu
      ON ccu.constraint_name = tc.constraint_name AND ccu.table_schema = tc.table_schema
    WHERE tc.constraint_type = 'FOREIGN KEY'
) AS fk
  ON fk.table_schema = c.table_schema AND fk.table_name = c.table_name
 AND fk.column_name = c.column_name
WHERE c.table_schema = 'public'
ORDER BY c.table_name, c.ordinal_position;
