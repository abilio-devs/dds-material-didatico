-- A foto da 2.0, numa célula só. Só lê: não muda nada. Salve como AAAA-MM-DD.json, fora do Git.
-- A senha e a chave dos sensores ficam de fora, de propósito: numa cópia perdida, elas seriam o maior estrago.
SELECT jsonb_build_object(
    'tirada_em', to_char(now() AT TIME ZONE 'America/Sao_Paulo', 'YYYY-MM-DD"T"HH24:MI:SS'),
    'conta',    (SELECT coalesce(jsonb_agg(to_jsonb(c) - 'senha' ORDER BY id), '[]') FROM v2.conta c),
    'aparelho', (SELECT coalesce(jsonb_agg(to_jsonb(a) - 'chave' ORDER BY id), '[]') FROM v2.aparelho a),
    'chamado',  (SELECT coalesce(jsonb_agg(to_jsonb(c) ORDER BY numero), '[]') FROM v2.chamado c),
    'passo',    (SELECT coalesce(jsonb_agg(to_jsonb(p) ORDER BY id), '[]') FROM v2.passo p)
) AS foto;
