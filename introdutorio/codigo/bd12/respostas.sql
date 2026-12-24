-- Lista de prática do BD12: as suas respostas (SQL).
-- Escreva UM comando embaixo de cada marcador "-- exercício N" (não apague os marcadores).
-- Teste cada comando no DBeaver e, quando quiser, confira tudo de uma vez:
--     python conferir_consultas.py respostas.sql
-- ou só um exercício:
--     python conferir_consultas.py respostas.sql --so 5
-- O conferidor monta o banco do livro (com os 80 vetores) num rascunho e desfaz tudo no fim.
-- Os enunciados completos estão no livro (Lista de prática do capítulo BD12).
-- As respostas de IA (exercícios 9 a 11) ficam no ia/respostas_ia.sql.

-- exercício 1
-- Quantos vetores há e quantos números cada um tem (vetores, dimensoes).

-- exercício 3
-- A distância do cosseno entre o chamado 1 e o 80, com 4 casas (distancia).

-- exercício 4
-- Número e descrição dos 3 chamados mais parecidos com o 21 (sem o próprio 21).

-- exercício 5
-- Os 5 mais parecidos com o chamado 2 que não estão fechados: numero, descricao, status,
-- distancia (3 casas), pela distância; no empate, pelo número.

-- exercício 6
-- Chamado novo "Impressora da secretaria sem toner de novo": número e descrição dos 3 mais
-- parecidos (o vetor sai do: python vetor_texto.py "Impressora da secretaria sem toner de novo").

-- exercício 7
-- Quantos chamados (sem contar o próprio) têm semelhança de pelo menos 0,8 com o chamado 1
-- (parecidos).

-- exercício 8
-- O chamado mais "típico" da categoria 'projetor e som': numero e descricao do chamado dela
-- mais perto do vetor médio, avg(embedding), da categoria.

-- exercício 13
-- Para cada chamado com status 'aberto': numero, descricao, o fechado mais parecido
-- (fechado_parecido) e quantas horas ele levou para fechar (horas, 1 casa), pelo número.

-- exercício 14
-- Pares da mesma sala com distância abaixo de 0,1: chamado_a, chamado_b (a < b), sala,
-- distancia (3 casas), pela distância; no empate, pelo chamado_a.
