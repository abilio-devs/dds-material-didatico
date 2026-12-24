-- Procedure do help desk (capítulo BD9): fechar um chamado, sempre do mesmo jeito.
-- Rode inteiro DEPOIS do 09_funcoes.sql. Pode rodar de novo (CREATE OR REPLACE).
-- Função devolve uma RESPOSTA (entra no SELECT). Procedure executa uma AÇÃO (chama com CALL).
-- Use: CALL fechar_chamado(63, 'T-027', 'Senha redefinida com a secretaria');
-- A procedure roda com as permissões de QUEM CHAMA: o técnico consegue, o atendente não.

CREATE OR REPLACE PROCEDURE fechar_chamado(p_numero INTEGER,
                                           p_matricula_tecnico VARCHAR,
                                           p_texto TEXT)
LANGUAGE plpgsql
AS $$
DECLARE
    v_status    VARCHAR(20);
    v_sequencia INTEGER;
BEGIN
    -- 1. Validar: o chamado existe? já fechou? o técnico escreveu o que fez?
    SELECT status INTO v_status FROM chamado WHERE numero = p_numero;
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Chamado % não existe', p_numero;
    ELSIF v_status = 'fechado' THEN
        RAISE EXCEPTION 'Chamado % já está fechado', p_numero;
    END IF;
    IF p_texto IS NULL OR btrim(p_texto) = '' THEN
        RAISE EXCEPTION 'Escreva o que foi feito no chamado %', p_numero;
    END IF;

    -- 2. O técnico entra no chamado, se ainda não estava (a associativa do BD3).
    --    Matrícula que não existe: a FK recusa sozinha.
    IF NOT EXISTS (SELECT 1 FROM chamado_tecnico
                    WHERE numero_chamado = p_numero
                      AND matricula_tecnico = p_matricula_tecnico) THEN
        INSERT INTO chamado_tecnico (numero_chamado, matricula_tecnico)
        VALUES (p_numero, p_matricula_tecnico);
    END IF;

    -- 3. O andamento final, com a próxima sequência do chamado (1, 2, 3...).
    SELECT coalesce(max(sequencia), 0) + 1 INTO v_sequencia
      FROM andamento WHERE numero_chamado = p_numero;
    INSERT INTO andamento (numero_chamado, sequencia, texto)
    VALUES (p_numero, v_sequencia, p_texto);

    -- 4. Fechar. (Depois do 09_triggers.sql, o trigger grava a data_fechamento sozinho;
    --    a linha da data fica aqui para a procedure funcionar mesmo sem o trigger.)
    UPDATE chamado
       SET status = 'fechado', data_fechamento = CURRENT_TIMESTAMP
     WHERE numero = p_numero;

    RAISE NOTICE 'Chamado % fechado (andamento %)', p_numero, v_sequencia;
END;
$$;
