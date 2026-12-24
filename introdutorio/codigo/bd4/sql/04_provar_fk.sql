-- Prova de que o banco confere a FK sozinho. Rode UM COMANDO DE CADA VEZ (Ctrl+Enter no DBeaver).
-- Os INSERT vêm prontos: você aprende a escrever INSERT no BD6.

-- 1. Uma prioridade e um usuário (dados inventados).
INSERT INTO prioridade (nivel, prazo) VALUES ('alta', 2);
INSERT INTO usuario (nome, email, setor) VALUES ('Denise Lopes', 'denise.l@example.com', 'Professores');

-- 2. Chamado com prioridade que não existe: o banco recusa.
INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario)
VALUES ('Projetor sem imagem', 'Lab 3', 'urgente', 1);

-- 3. Chamado de usuário que não existe: o banco recusa.
INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario)
VALUES ('Projetor sem imagem', 'Lab 3', 'alta', 99);

-- 4. Tudo certo: o banco aceita e preenche numero, status e data_abertura sozinho.
INSERT INTO chamado (descricao, sala, nivel_prioridade, id_usuario)
VALUES ('Projetor sem imagem', 'Lab 3', 'alta', 1);
SELECT numero, nivel_prioridade, status, data_abertura FROM chamado;

-- 5. Apagar a prioridade que um chamado usa: o banco recusa (a FK protege).
DROP TABLE prioridade;

-- 6. Digitar o número do chamado: o IDENTITY ALWAYS recusa.
INSERT INTO chamado (numero, descricao, sala, nivel_prioridade, id_usuario)
VALUES (50, 'Mouse com defeito', '204', 'alta', 1);

-- Fim: para deixar o banco vazio de novo, rode o 04_apagar_tabelas.sql e depois o 04_criar_tabelas.sql.
