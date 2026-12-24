-- Capítulo BD11, Passo 4: perguntas de série temporal sobre as leituras da estação.
SET search_path TO estacao;

-- 4.1 Quantas leituras cada sessão tem, e de quando a quando
SELECT codigo_sessao, count(*) AS leituras,
       min(data_hora) AS primeira, max(data_hora) AS ultima
FROM leitura
GROUP BY codigo_sessao
ORDER BY codigo_sessao;

-- 4.2 Uma janela de 1 minuto: as 12 leituras das 13h40 de 8/12
SELECT data_hora, temp_c, umid_pct, ventilador
FROM leitura
WHERE data_hora >= '2026-12-08 13:40' AND data_hora < '2026-12-08 13:41'
ORDER BY data_hora;

-- 4.3 Por hora: quantas, média, mínima e máxima da temperatura, e alertas
SELECT date_trunc('hour', data_hora) AS hora,
       count(*) AS leituras,
       round(avg(temp_c), 1) AS media,
       min(temp_c) AS minima,
       max(temp_c) AS maxima,
       count(*) FILTER (WHERE alerta) AS alertas
FROM leitura
GROUP BY hora
ORDER BY hora;

-- 4.4 Por minuto, numa sessão: os minutos mais quentes da tarde de 8/12
SELECT date_trunc('minute', data_hora) AS minuto,
       round(avg(temp_c), 2) AS media,
       bool_or(ventilador) AS ventilador_ligou
FROM leitura
WHERE codigo_sessao = '2026-12-08-lab2'
GROUP BY minuto
HAVING avg(temp_c) >= 27.8
ORDER BY media DESC, minuto
LIMIT 5;

-- 4.5 Por sessão: o ventilador ficou ligado quanto tempo? E os alertas, por quê?
SELECT codigo_sessao,
       round(avg(ventilador::int) * 100) AS pct_ventilador,
       count(*) FILTER (WHERE alerta) AS alertas,
       count(*) FILTER (WHERE temp_c >= 28) AS por_calor,
       count(*) FILTER (WHERE umid_pct > 70) AS por_umidade
FROM leitura
GROUP BY codigo_sessao
ORDER BY codigo_sessao;

-- 4.6 O índice da data_hora: o plano da consulta 4.2
EXPLAIN
SELECT data_hora, temp_c
FROM leitura
WHERE data_hora >= '2026-12-08 13:40' AND data_hora < '2026-12-08 13:41';
