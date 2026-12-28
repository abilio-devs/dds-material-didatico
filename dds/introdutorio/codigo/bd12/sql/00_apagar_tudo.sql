-- Apaga TUDO o que os scripts 04 a 12 criam no banco do help desk (projeto final, BD12),
-- para provar que o repositório sobe o banco do zero. Rode como o dono do banco.
-- Não tem volta: antes, um backup (pg_dump, BD9) ou um branch no Neon.
-- O conferir_projeto.py --do-zero roda este arquivo e todos os outros numa transação que
-- ele DESFAZ no fim: assim dá para testar o "do zero" sem perder nada.
-- Ordem: o contrário da criação (quem aponta sai antes de quem é apontado).
-- A extensão vector fica: ela é do banco, e não do projeto.

-- 12: os vetores
DROP TABLE IF EXISTS chamado_vetor;

-- 11: a estação, no esquema estacao
DROP TABLE IF EXISTS estacao.leitura;
DROP TABLE IF EXISTS estacao.sessao;

-- 09: triggers, funções, procedure e auditoria (o mesmo do 09_apagar.sql)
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

-- 08: perfis e pessoas (o 08_apagar_perfis.sql, só se eles existem) e as views
-- Como no 08_apagar_perfis.sql: o DROP OWNED tira as permissões dos perfis (o dono faz parte
-- deles); as pessoas não têm permissão própria, e saem com DROP ROLE.
DO $$
DECLARE
    v_papel TEXT;
BEGIN
    FOREACH v_papel IN ARRAY ARRAY['atendente_role', 'tecnico_role', 'gestor_role'] LOOP
        IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = v_papel) THEN
            EXECUTE format('DROP OWNED BY %I', v_papel);
        END IF;
    END LOOP;
    FOREACH v_papel IN ARRAY ARRAY['rita_lopes', 'ana_souza', 'jonas_pires', 'app_chamados',
                                   'atendente_role', 'tecnico_role', 'gestor_role'] LOOP
        EXECUTE format('DROP ROLE IF EXISTS %I', v_papel);
    END LOOP;
END;
$$;
DROP VIEW IF EXISTS vw_prazo_estourado;
DROP VIEW IF EXISTS vw_fila_abertos;
DROP VIEW IF EXISTS vw_chamados_por_tecnico;
DROP VIEW IF EXISTS vw_usuario_publico;
DROP VIEW IF EXISTS vw_contato_usuario;

-- 04: as dez tabelas (o mesmo do 04_apagar_tabelas.sql)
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
