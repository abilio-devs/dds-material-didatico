-- Funções em PL/pgSQL do help desk (capítulo BD9): lógica de programação dentro do banco.
-- Rode inteiro (Alt+X no DBeaver) DEPOIS do 04, 05, 06 e 08. Pode rodar de novo:
-- o CREATE OR REPLACE troca o corpo da função e mantém o nome.
-- Nomes: fn_ na frente da função; p_ = parâmetro (o que entra); v_ = variável (de dentro).
-- O corpo fica entre $$ e $$ (a "moldura"): lá dentro, o ; não encerra o CREATE.

-- F1. Classificar pelo prazo: recebe as horas em aberto e o prazo (em horas) e devolve o texto.
--     Sem SELECT: tudo chega pelos parâmetros. Os testes vão da condição MAIS exigente
--     para a mais fraca (o IF para no primeiro "sim").
CREATE OR REPLACE FUNCTION fn_classificar_prazo(p_horas NUMERIC, p_prazo INTEGER)
RETURNS TEXT
LANGUAGE plpgsql
AS $$
BEGIN
    IF p_horas > p_prazo THEN
        RETURN 'atrasado';
    ELSIF p_horas > 0.75 * p_prazo THEN      -- já passou de 3/4 do prazo
        RETURN 'atenção';
    ELSE
        RETURN 'no prazo';
    END IF;
END;
$$;

-- F2. Horas em aberto de um chamado: da abertura até o fechamento (se fechou)
--     ou até "agora". O p_agora tem valor padrão (o relógio do servidor), mas aceita
--     outra hora: assim dá para testar com casos conhecidos.
CREATE OR REPLACE FUNCTION fn_horas_aberto(p_numero INTEGER,
                                           p_agora TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
RETURNS NUMERIC
LANGUAGE plpgsql
AS $$
DECLARE
    v_abertura   TIMESTAMP;
    v_fechamento TIMESTAMP;
    v_fim        TIMESTAMP;
BEGIN
    SELECT data_abertura, data_fechamento
      INTO v_abertura, v_fechamento
      FROM chamado
     WHERE numero = p_numero;
    IF NOT FOUND THEN                          -- o SELECT não achou nenhuma linha
        RAISE EXCEPTION 'Chamado % não existe', p_numero;
    END IF;
    v_fim := coalesce(v_fechamento, p_agora);  -- fechou? conta até o fechamento
    RETURN round(extract(epoch FROM v_fim - v_abertura) / 3600, 1);
END;
$$;

-- F3. Situação do chamado: busca (SELECT INTO), depois decide (IF), e chama as outras duas.
CREATE OR REPLACE FUNCTION fn_situacao_chamado(p_numero INTEGER,
                                               p_agora TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
RETURNS TEXT
LANGUAGE plpgsql
AS $$
DECLARE
    v_status VARCHAR(20);
    v_prazo  INTEGER;
BEGIN
    SELECT c.status, p.prazo
      INTO v_status, v_prazo
      FROM chamado c
      JOIN prioridade p ON p.nivel = c.nivel_prioridade
     WHERE c.numero = p_numero;
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Chamado % não existe', p_numero;
    END IF;
    IF v_status = 'fechado' THEN
        RETURN 'fechado';
    END IF;
    RETURN fn_classificar_prazo(fn_horas_aberto(p_numero, p_agora), v_prazo);
END;
$$;

-- F4. Laço FOR: percorre a fila, um chamado por vez, e conta os de uma situação.
--     (Em SQL dá para fazer sem laço, com GROUP BY: veja o Passo 3. O laço está aqui
--     para você ver o FOR do LP8 dentro do banco.)
CREATE OR REPLACE FUNCTION fn_contar_situacao(p_situacao TEXT,
                                              p_agora TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
RETURNS INTEGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_total  INTEGER := 0;
    v_numero INTEGER;
BEGIN
    FOR v_numero IN SELECT numero FROM chamado WHERE status <> 'fechado' ORDER BY numero LOOP
        IF fn_situacao_chamado(v_numero, p_agora) = p_situacao THEN
            v_total := v_total + 1;
        END IF;
    END LOOP;
    RETURN v_total;
END;
$$;
