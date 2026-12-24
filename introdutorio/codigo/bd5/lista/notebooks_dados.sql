-- Dados do carrinho de notebooks (inventados). Rode depois do notebooks_bd4.sql.
SET search_path TO notebooks;
INSERT INTO aluno (matricula, nome, turma) VALUES
    ('A2601', 'Bia Torres', '2DS-A'),
    ('A2602', 'Davi Lima',  '2DS-A'),
    ('A2615', 'Enzo Rocha', '2DS-B');
INSERT INTO notebook (patrimonio, modelo, com_carregador) VALUES
    ('PAT-0701', 'Lenovo E14', TRUE),
    ('PAT-0702', 'Lenovo E14', TRUE),
    ('PAT-0703', 'Acer A315',  FALSE);
INSERT INTO emprestimo (retirada, devolucao, patrimonio_notebook, matricula_aluno) VALUES
    ('2026-12-14 07:30', '2026-12-14 11:50', 'PAT-0701', 'A2601'),
    ('2026-12-15 07:35', NULL,               'PAT-0702', 'A2602');
