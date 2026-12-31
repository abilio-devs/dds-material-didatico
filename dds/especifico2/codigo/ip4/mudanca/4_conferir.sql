-- Depois do COMMIT. Só lê. As consultas 2, 3 e 4 devem voltar vazias.
-- 1. O balanço: na mala = na nova + ficaram de fora.
SELECT (SELECT count(*) FROM chegada.chamado) AS na_mala,
       (SELECT count(*) FROM nova.chamado) AS na_nova,
       (SELECT count(*) FROM chegada.chamado WHERE problema LIKE '[VALIDAÇÃO]%') AS de_fora,
       (SELECT count(*) FROM nova.chamado_antigo) AS no_arquivo;

-- 2. Algum chamado de verdade se perdeu? Escreva.

-- 3. Algum texto, sala, prioridade ou hora mudou no caminho? Escreva. Dica: IS DISTINCT FROM.

-- 4. Alguém está "em atendimento" sem ninguém atendendo? Escreva.

-- 5. O próximo número é maior do que todos os que já foram usados?
SELECT last_value AS ultimo_entregue, (SELECT max(numero) FROM chegada.chamado) AS maior_da_velha FROM nova.chamado_numero_seq;
