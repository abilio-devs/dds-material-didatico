-- A foto da casa velha: tudo o que há nela, numa célula só. Este arquivo só lê.
-- Copie a célula inteira para um arquivo novo, velha.json, FORA do Git.
SELECT jsonb_build_object(
    'tirada_em',   now(),
    'tecnicos',    (SELECT coalesce(jsonb_agg(to_jsonb(t) ORDER BY t.matricula), '[]') FROM velha.tecnico t),
    'chamados',    (SELECT coalesce(jsonb_agg(to_jsonb(c) ORDER BY c.numero), '[]') FROM velha.chamado c),
    'comentarios', (SELECT coalesce(jsonb_agg(to_jsonb(m) ORDER BY m.id), '[]') FROM velha.comentario m)
) AS foto;
