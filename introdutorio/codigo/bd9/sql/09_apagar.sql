-- Apaga o que o BD9 criou (funções, procedure, triggers e a tabela de auditoria).
-- Rode ANTES do 08_apagar_views.sql e do 04_apagar_tabelas.sql, para recriar do zero.
-- (O DROP TABLE chamado também apagaria os triggers, mas não as funções.)
DROP TRIGGER IF EXISTS trg_chamado_auditoria ON chamado;
DROP TRIGGER IF EXISTS trg_chamado_fechamento ON chamado;
DROP TABLE IF EXISTS auditoria_chamado;
DROP FUNCTION IF EXISTS fn_auditar_chamado();
DROP FUNCTION IF EXISTS fn_registrar_fechamento();
DROP PROCEDURE IF EXISTS fechar_chamado(INTEGER, VARCHAR, TEXT);
DROP FUNCTION IF EXISTS fn_contar_situacao(TEXT, TIMESTAMP);
DROP FUNCTION IF EXISTS fn_situacao_chamado(INTEGER, TIMESTAMP);
DROP FUNCTION IF EXISTS fn_horas_aberto(INTEGER, TIMESTAMP);
DROP FUNCTION IF EXISTS fn_classificar_prazo(NUMERIC, INTEGER);
