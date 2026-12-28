-- Lista de prática do BD11 (exercícios em SQL): as suas respostas.
-- Escreva UM comando embaixo de cada marcador "-- exercício N" (não apague os marcadores).
-- Teste cada comando no DBeaver (com SET search_path TO estacao;) e confira:
--     python conferir_consultas.py respostas_estacao.sql --esperado esperado_estacao.json
-- ou só um:  ... --so 6
-- O conferidor monta as tabelas e as 4.641 leituras do livro num rascunho e desfaz tudo
-- no fim: o seu esquema estacao não muda. Os enunciados completos estão no livro.

-- exercício 1
-- Quantas leituras cada local tem (local e leituras), pelo local. Precisa da tabela sessao.

-- exercício 2
-- As 5 leituras mais quentes: data_hora, temp_c e codigo_sessao; no empate, a mais antiga antes.

-- exercício 3
-- Quantas leituras têm alerta E umidade acima de 70 %.

-- exercício 4
-- As leituras de 11/12/2026 das 14h20 até antes das 14h25: data_hora, umid_pct e alerta, pela data_hora.

-- exercício 5
-- Por dia: dia, leituras, umidade média (1 casa) e alertas, pelo dia.

-- exercício 6
-- Por sessão: codigo_sessao e os minutos de ventilador ligado (1 casa), do maior para o menor;
-- no empate, pelo código.

-- exercício 7
-- Na sessão 2026-12-11-lab2, os minutos com umidade média acima de 70 %: minuto e umidade
-- (1 casa), pelo minuto.

-- exercício 8
-- Por sessão que teve alerta: codigo_sessao, o primeiro e o último alerta, pelo código.

-- exercício 13
-- Por sessão: a temperatura média dos 10 primeiros minutos (inicio), a dos minutos 20 a 30
-- (meia_hora) e quanto esquentou (meia_hora - inicio), as três com 1 casa; da que mais
-- esquentou para a que menos; no empate, pelo código.
