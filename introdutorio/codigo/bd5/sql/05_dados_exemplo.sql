-- Uma semana de uso do help desk do laboratório (dados inventados).
-- Rode DEPOIS do 04_criar_tabelas.sql, com as tabelas vazias. Os INSERT vêm prontos:
-- você aprende a escrever INSERT no BD6. Hoje eles servem para o banco ter dados
-- (e alguns problemas escondidos) antes de ganhar as regras novas.

INSERT INTO prioridade (nivel, prazo) VALUES
    ('alta', 2),
    ('média', 24),
    ('baixa', -120);                       -- alguém digitou o sinal de menos

INSERT INTO categoria (nome) VALUES        -- id 1 a 7, na ordem
    ('computador'),
    ('rede'),
    ('impressora'),
    ('projetor e som'),
    ('periférico'),
    ('acesso e senha'),
    ('Rede');                              -- a mesma categoria, com R maiúsculo

INSERT INTO usuario (nome, email, setor) VALUES   -- id 1 a 7, na ordem
    ('Caio Nunes',   'caio.nunes@example.com',   'Professores'),
    ('Denise Lopes', 'denise.lopes@example.com', 'Professores'),
    ('Jonas Pires',  'jonas.pires@example.com',  'Coordenação'),
    ('Rui Gomes',    'rui.gomes@example.com',    'Secretaria'),
    ('Marta Reis',   'marta.reis@example.com',   'Biblioteca'),
    ('Lia Prado',    'lia.prado@example.com',    'Coordenação'),
    ('Caio Nunes',   'caio.nunes@example.com',   'Professores');  -- cadastrado duas vezes

INSERT INTO telefone_usuario (id_usuario, telefone) VALUES
    (2, '(11) 98765-0002'),
    (3, '(11) 98765-0003'),
    (3, '(11) 3456-0103'),
    (5, '(11) 98765-0005'),
    (6, '(11) 98765-0006');

INSERT INTO tecnico (matricula, nome, email) VALUES
    ('T-011', 'Ana Souza',  'ana.souza@example.com'),
    ('T-014', 'Bruno Dias', 'bruno.dias@example.com'),
    ('T-020', 'Carla Mota', 'carla.mota@example.com');

INSERT INTO equipamento (patrimonio, tipo, sala) VALUES
    ('PAT-0212', 'computador', '204'),
    ('PAT-0502', 'computador', 'Secretaria'),
    ('PAT-0701', 'notebook',   NULL),          -- carrinho: sem sala fixa
    ('PAT-0702', 'notebook',   NULL),
    ('PAT-0703', 'notebook',   NULL),
    ('PAT-0501', 'impressora', 'Secretaria'),
    ('PAT-0510', 'impressora', 'Biblioteca'),
    ('PAT-0350', 'projetor',   'Lab 3'),
    ('PAT-0150', 'projetor',   '105');

-- Chamados 1 a 6. O 5 tem um status fora da lista que a equipe combinou.
INSERT INTO chamado (descricao, sala, nivel_prioridade, status, data_abertura, id_usuario, id_categoria) VALUES
    ('Computador 12 não liga',       '204',        'média', 'fechado',        '2026-12-14 08:10', 1, 1),
    ('Projetor sem imagem',          'Lab 3',      'alta',  'em atendimento', '2026-12-14 09:30', 2, 4),
    ('Sem internet na sala inteira', '105',        'alta',  'aberto',         '2026-12-15 10:05', 3, 7),
    ('Impressora atolando papel',    'Secretaria', 'média', 'aberto',         '2026-12-16 14:20', 4, 3),
    ('Senha do aluno expirou',       'Biblioteca', 'média', 'resolvido',      '2026-12-17 11:00', 5, 6),
    ('Projetor sem imagem',          'Lab 3',      'alta',  'aberto',         '2026-12-17 13:45', 2, NULL);

INSERT INTO chamado_equipamento (numero_chamado, patrimonio_equipamento, observacao) VALUES
    (1, 'PAT-0212', 'Fonte trocada'),
    (2, 'PAT-0350', NULL),
    (4, 'PAT-0501', NULL),
    (6, 'PAT-0350', NULL);

INSERT INTO chamado_tecnico (numero_chamado, matricula_tecnico, data_atendimento) VALUES
    (1, 'T-011', '2026-12-14'),
    (2, 'T-014', '2026-12-14'),
    (5, 'T-014', '2026-12-17'),
    (6, 'T-014', '2026-12-17');

INSERT INTO andamento (numero_chamado, sequencia, data_hora, texto) VALUES
    (1, 1, '2026-12-14 08:40', 'Fonte queimada; trocada pela reserva'),
    (1, 2, '2026-12-14 09:05', 'Computador ligou; chamado fechado'),
    (2, 1, '2026-12-14 10:00', 'Cabo HDMI testado; problema no projetor'),
    (6, 1, '2026-12-17 14:00', 'Mesmo problema do chamado 2: aberto em dobro');
