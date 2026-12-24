-- Lista de prática do BD6: as suas respostas.
-- Escreva UM comando embaixo de cada marcador "-- exercício N" (não apague os marcadores).
-- Teste cada comando no DBeaver e, quando quiser, confira tudo de uma vez:
--     python conferir_consultas.py respostas.sql
-- ou só um exercício:
--     python conferir_consultas.py respostas.sql --so 6
-- O conferidor monta o banco do livro num rascunho e desfaz tudo no fim: o seu banco não muda.
-- Os enunciados completos estão no livro (Lista de prática do capítulo BD6).

-- exercício 1a
-- Matrícula e nome de todos os técnicos, em ordem alfabética de nome.

-- exercício 1b
-- Os setores dos usuários, sem repetir, em ordem alfabética.

-- exercício 2
-- Número, descrição e sala dos chamados de prioridade alta, do mais novo para o mais antigo.

-- exercício 3
-- Nome e e-mail dos usuários sem setor.

-- exercício 5
-- Número, descrição e status dos chamados que não estão fechados, por número.

-- exercício 6
-- Número e data de abertura dos chamados abertos de 1º a 7 de dezembro de 2026
-- (os dois dias inteiros), pela data de abertura.

-- exercício 7
-- Número, sala e prioridade dos chamados de prioridade alta das salas 204 e Lab 3.

-- exercício 8
-- Número e descrição dos chamados que falam de impressora (com maiúscula ou não).

-- exercício 9
-- Número, status e prioridade dos chamados que não estão fechados e são de prioridade
-- alta ou média, por número.

-- exercício 10
-- Número, descrição e data de fechamento dos 3 chamados fechados mais recentemente.

-- exercício 11
-- Página 3 da lista de chamados, 8 por página, por número: número e descrição.

-- exercício 12
-- Número e descrição dos chamados abertos nos últimos 7 dias (de CURRENT_DATE menos 7 dias em diante).

-- exercício 13a
-- Número dos chamados fechados no mesmo dia em que foram abertos.

-- exercício 13b
-- Número e tempo de atendimento (com o nome tempo) dos chamados que levaram mais de
-- 24 horas para fechar, do mais demorado para o mais rápido.

-- exercício 14a
-- Número e máquinas afetadas (como número, com o nome maquinas) dos chamados com
-- 10 máquinas paradas ou mais, por número. A chave está no detalhes_tecnicos.

-- exercício 14b
-- Número e sala dos chamados em que o técnico já testou o "cabo hdmi" (chave testes).

-- exercício 15a
-- UPDATE: o chamado 74 passou para 'em atendimento'.

-- exercício 15b
-- INSERT: chamado novo "Tomada da bancada 2 sem energia", sala Lab 3, prioridade alta,
-- aberto pelo usuário 7, sem categoria. O banco devolve o número e o status (RETURNING).

-- exercício 15c
-- DELETE: o andamento 2 do chamado 19 foi anotado no chamado errado. Apague só ele.
