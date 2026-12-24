-- O detalhe técnico de cada chamado na coluna detalhes_tecnicos (JSONB).
-- Rode DEPOIS do 05_restricoes.sql (é ele que cria a coluna).
-- As chaves mudam conforme a categoria do chamado:
--   hardware (computador, impressora, projetor e som, periférico): componente, sintoma, testes
--   rede:                                                            ponto, ip, sintoma, maquinas_afetadas
--   software (acesso e senha):                                       sistema, versao, mensagem_erro
-- O patrimônio do equipamento NÃO entra no JSON: ele já está na chamado_equipamento, com FK.
-- Aspas SIMPLES por fora (é um texto para o SQL), aspas DUPLAS por dentro (é JSON).
-- UPDATE e INSERT são do BD6: aqui vêm prontos.

-- 1. Os chamados que já estavam no banco ganham o detalhe (UPDATE = alterar a linha).
--    O chamado 6 (o repetido, ainda sem categoria) fica sem detalhe: vazio é permitido.
UPDATE chamado SET detalhes_tecnicos = '{"componente": "fonte", "sintoma": "não liga", "testes": ["tomada", "cabo de força"]}'
WHERE numero = 1;
UPDATE chamado SET detalhes_tecnicos = '{"componente": "lâmpada", "sintoma": "sem imagem", "testes": ["cabo hdmi", "tomada"]}'
WHERE numero = 2;
UPDATE chamado SET detalhes_tecnicos = '{"ponto": "P-105-01", "sintoma": "sem internet", "maquinas_afetadas": 30, "switch": {"andar": 1, "porta": 12}}'
WHERE numero = 3;
UPDATE chamado SET detalhes_tecnicos = '{"componente": "rolo de tração", "sintoma": "atola papel", "testes": ["papel novo"], "garantia": true}'
WHERE numero = 4;
UPDATE chamado SET detalhes_tecnicos = '{"sistema": "Portal do aluno", "versao": "3.2", "mensagem_erro": "Senha expirada"}'
WHERE numero = 5;

-- 2. Três chamados novos, já com o detalhe (INSERT = linha nova). Categoria 2 = rede, 6 = acesso e senha.
INSERT INTO chamado (descricao, sala, nivel_prioridade, data_abertura, id_usuario, id_categoria, detalhes_tecnicos) VALUES
    ('Wi-Fi caindo na biblioteca', 'Biblioteca', 'média', '2026-12-18 09:00', 3, 2,
     '{"ponto": "AP-BIB-01", "ip": "10.0.9.1", "sintoma": "cai a cada 10 minutos", "maquinas_afetadas": 9}'),
    ('Bancada 2 sem internet', 'Lab 3', 'alta', '2026-12-18 10:30', 2, 2,
     '{"ponto": "P-LAB3-07", "ip": "10.0.3.47", "sintoma": "sem internet", "maquinas_afetadas": 12, "switch": {"andar": 2, "porta": 7}}'),
    ('Diário de classe recusa o login', '204', 'média', '2026-12-18 11:15', 1, 6,
     '{"sistema": "Diário de classe", "versao": "2.8", "mensagem_erro": "Usuário bloqueado"}');
