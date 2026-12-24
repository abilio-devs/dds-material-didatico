-- Apaga as 10 tabelas do help desk, COM OS DADOS, para recriar do zero.
-- Ordem contrária à da criação: primeiro quem aponta, depois quem é apontado.
-- Use só antes de rodar de novo o 04_criar_tabelas.sql.
DROP TABLE IF EXISTS andamento;
DROP TABLE IF EXISTS chamado_tecnico;
DROP TABLE IF EXISTS chamado_equipamento;
DROP TABLE IF EXISTS chamado;
DROP TABLE IF EXISTS telefone_usuario;
DROP TABLE IF EXISTS equipamento;
DROP TABLE IF EXISTS prioridade;
DROP TABLE IF EXISTS categoria;
DROP TABLE IF EXISTS tecnico;
DROP TABLE IF EXISTS usuario;
