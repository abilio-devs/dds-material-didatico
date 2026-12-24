-- Lista de prática do BD9: as suas respostas (exercícios 1 a 13, conferidos pelo programa).
-- Escreva embaixo de cada marcador "-- exercício N" (não apague os marcadores).
-- Teste cada comando no DBeaver e, quando quiser, confira tudo de uma vez:
--     python conferir_consultas.py respostas.sql
-- ou só um exercício:
--     python conferir_consultas.py respostas.sql --so 6
-- O conferidor monta o banco do livro (com as views do BD8 e as funções e triggers do BD9)
-- num rascunho e desfaz tudo no fim: o seu banco não muda.
-- Exercícios 1 e 5 (consultas): UM comando só. Os outros (funções, procedures, triggers):
-- quantos comandos precisar (a função e depois o trigger); o conferidor roda o bloco e
-- depois os casos de teste. Cada bloco roda SOZINHO: se ele usa a função de outro
-- exercício, copie a função para o bloco também.
-- O exercício 14 é em Python (pytest lista) e o 15 é o ensaio de backup (sem arquivo).

-- exercício 1
-- A fila em 18/12/2026 às 9h10: número, prioridade e situação (fn_situacao_chamado), pelo número.

-- exercício 2
-- Função fn_prazo_horas(p_nivel VARCHAR) RETURNS INTEGER: o prazo da prioridade (SELECT INTO).

-- exercício 3
-- Função fn_carga(p_total INTEGER) RETURNS TEXT: o pseudocódigo do livro, em PL/pgSQL.

-- exercício 4
-- Função fn_carga_tecnico(p_matricula VARCHAR) RETURNS TEXT (copie a fn_carga em cima dela).

-- exercício 5
-- Sem laço: situação (em 18/12 às 9h10) e quantos chamados, de TODOS os 80, do maior para o
-- menor; no empate, pela situação.

-- exercício 6
-- CREATE OR REPLACE da fn_horas_aberto: recusar hora antes da abertura.

-- exercício 7
-- Função fn_texto_andamentos(p_numero INTEGER) RETURNS TEXT, com laço FOR.

-- exercício 8
-- Procedure abrir_chamado(p_descricao, p_sala, p_nivel, p_id_usuario), com validação.

-- exercício 9
-- Procedure reabrir_chamado(p_numero, p_motivo).

-- exercício 10
-- Trigger trg_chamado_padronizar (BEFORE INSERT): sala e descrição sem espaço sobrando.

-- exercício 11
-- Trigger trg_chamado_nao_apagar (BEFORE DELETE): chamado não se apaga.

-- exercício 12
-- Trigger trg_andamento_inicia (AFTER INSERT em andamento): o aberto vira em atendimento.

-- exercício 13
-- Tabela auditoria_usuario + trigger trg_usuario_auditoria: quais colunas mudaram, sem os valores.
