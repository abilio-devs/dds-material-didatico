-- Passos 1 e 2 do BD6: os primeiros INSERT, digitados à mão, no banco vazio.
-- Antes: 04_apagar_tabelas.sql, 04_criar_tabelas.sql e 05_restricoes.sql (tabelas vazias, com as regras).
-- Rode UM COMANDO DE CADA VEZ (Ctrl+Enter no DBeaver) e leia a resposta do banco.
-- Os comandos marcados com "ERRO DE PROPÓSITO" devem ser recusados.

-- Passo 1. Uma linha: tabela, lista de colunas e valores, na mesma ordem.
INSERT INTO prioridade (nivel, prazo) VALUES ('alta', 2);
INSERT INTO usuario (nome, email, setor) VALUES ('Caio Nunes', 'caio.nunes@example.com', 'Professores');
SELECT * FROM usuario;

-- ERRO DE PROPÓSITO: sem a lista de colunas, o nome cai no id_usuario (a primeira coluna).
INSERT INTO usuario VALUES ('Denise Lopes', 'denise.lopes@example.com', 'Professores');
-- ERRO DE PROPÓSITO: o IDENTITY é do banco; ninguém digita o número.
INSERT INTO usuario (id_usuario, nome, email) VALUES (2, 'Denise Lopes', 'denise.lopes@example.com');
-- ERRO DE PROPÓSITO: aspas duplas são nome de coluna, não texto.
INSERT INTO usuario (nome, email, setor) VALUES ('Denise Lopes', 'denise.lopes@example.com', "Professores");

-- O chamado do balcão: status e data_abertura ficam com o DEFAULT do BD4.
INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario)
VALUES ('Computador 12 não liga', '204', 'alta', 1);
SELECT numero, descricao, status, data_abertura, data_fechamento FROM chamado;

-- ERRO DE PROPÓSITO: a prioridade 'média' ainda não existe (ordem das FKs).
INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario)
VALUES ('Projetor sem imagem', 'Lab 3', 'média', 1);
-- ERRO DE PROPÓSITO: o status tem de ser da lista do BD5.
INSERT INTO chamado (descricao, sala, nivel_prioridade, status, id_usuario)
VALUES ('Projetor sem imagem', 'Lab 3', 'alta', 'Aberto', 1);

-- Passo 2. Várias linhas num comando só: vírgula entre os parênteses.
INSERT INTO prioridade (nivel, prazo) VALUES
    ('média', 24),
    ('baixa', 120);
INSERT INTO categoria (nome) VALUES ('computador'), ('rede'), ('impressora');

-- RETURNING: o banco devolve o que acabou de gravar (o número que ele gerou).
INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario, id_categoria)
VALUES ('Projetor sem imagem', 'Lab 3', 'média', 1, NULL)
RETURNING numero, status, data_abertura;

INSERT INTO usuario (nome, email, setor) VALUES
    ('Denise Lopes', 'denise.lopes@example.com', 'Professores'),
    ('Hugo Martins', 'hugo.martins@example.com', NULL)
RETURNING id_usuario, nome;
