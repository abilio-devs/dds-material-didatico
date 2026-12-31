-- Os chamados resolvidos do Help Desk, numa célula só, no formato do contar.py. Só lê, e não traz nome de ninguém.
-- Minutos: de quando a equipe assumiu até quando resolveu. O tipo e o assunto são vocês que preenchem.
SELECT 'numero;aberto_em;sala;tipo;assunto;minutos;nivel;reaberto;atendente;problema' || E'\n' || string_agg(
    concat_ws(';', c.numero, to_char(c.aberto_em, 'YYYY-MM-DD HH24:MI'), replace(c.sala, ';', ','), 'PREENCHER', 'PREENCHER',
        greatest(1, round(extract(epoch FROM r.quando - a.quando) / 60)), 1, 'não', '-',
        translate(c.problema, E';\n\r"', ',  ')), E'\n' ORDER BY c.numero) AS chamados
FROM v2.chamado c
JOIN LATERAL (SELECT min(quando) AS quando FROM v2.passo WHERE chamado = c.numero AND acao = 'ASSUMIDO') a ON a.quando IS NOT NULL
JOIN LATERAL (SELECT max(quando) AS quando FROM v2.passo WHERE chamado = c.numero AND acao = 'RESOLVIDO') r ON r.quando IS NOT NULL;
