-- Apaga as views do BD8. Rode ANTES do 04_apagar_tabelas.sql: com as views no banco,
-- o DROP TABLE recusa ("cannot drop table ... because other objects depend on it").
-- Ordem: primeiro a view que lê outra view.
DROP VIEW IF EXISTS vw_prazo_estourado;
DROP VIEW IF EXISTS vw_fila_abertos;
DROP VIEW IF EXISTS vw_chamados_por_tecnico;
DROP VIEW IF EXISTS vw_usuario_publico;
DROP VIEW IF EXISTS vw_contato_usuario;
