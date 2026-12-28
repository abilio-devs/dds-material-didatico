-- Migração 05: as regras que faltavam no banco do help desk (capítulo BD5).
-- Roda UMA VEZ, por cima das tabelas do 04_criar_tabelas.sql, com ou sem dados.
-- Tudo entre BEGIN e COMMIT: se um comando falhar, nada muda (tudo ou nada).
-- Antes, rode o 05_procurar_problemas.sql: dado velho que quebra a regra trava a migração.
-- Nomes das regras: ck_ = CHECK, uq_ = UNIQUE, depois a tabela e a coluna.

BEGIN;

-- 1. CHECK: prazo só positivo (o BD4 aceitava -5 horas).
ALTER TABLE prioridade
    ADD CONSTRAINT ck_prioridade_prazo CHECK (prazo > 0);

-- 2. CHECK: status só da lista que a equipe combinou.
ALTER TABLE chamado
    ADD CONSTRAINT ck_chamado_status
    CHECK (status IN ('aberto', 'em atendimento', 'fechado'));

-- 3. ALTER TYPE + UNIQUE: e-mail cabe até 254 caracteres (o máximo que um e-mail
--    pode ter) e não se repete. O 120 do BD4 cortaria e-mails longos.
ALTER TABLE usuario
    ALTER COLUMN email TYPE VARCHAR(254);
ALTER TABLE usuario
    ADD CONSTRAINT uq_usuario_email UNIQUE (email);
ALTER TABLE tecnico
    ALTER COLUMN email TYPE VARCHAR(254);
ALTER TABLE tecnico
    ADD CONSTRAINT uq_tecnico_email UNIQUE (email);

-- 4. Categoria padronizada: sempre minúscula, sem espaço sobrando, e sem repetir.
--    Só o UNIQUE deixaria passar 'rede' e 'Rede' (para o banco, são textos diferentes).
ALTER TABLE categoria
    ADD CONSTRAINT ck_categoria_nome CHECK (nome = lower(btrim(nome)));
ALTER TABLE categoria
    ADD CONSTRAINT uq_categoria_nome UNIQUE (nome);

-- 5. ADD COLUMN + CHECK entre duas colunas: quando o chamado foi fechado.
--    Vazio enquanto não fecha; se tiver data, não pode ser antes da abertura.
--    Com a coluna vazia, a conta dá "não sei" (NULL), e o CHECK só recusa o que dá FALSO.
ALTER TABLE chamado
    ADD COLUMN data_fechamento TIMESTAMP;
ALTER TABLE chamado
    ADD CONSTRAINT ck_chamado_fechamento CHECK (data_fechamento >= data_abertura);

-- 6. ADD COLUMN JSONB: o detalhe técnico do chamado, que muda conforme a categoria
--    (hardware: componente, sintoma; rede: ponto, ip, sintoma; software: sistema, versao,
--    mensagem_erro). Sem NOT NULL: chamado sem detalhe técnico pode existir.
--    Se existir, é um objeto { }. O patrimônio NÃO vai aqui: ele já está na chamado_equipamento.
ALTER TABLE chamado
    ADD COLUMN detalhes_tecnicos JSONB;
ALTER TABLE chamado
    ADD CONSTRAINT ck_chamado_detalhes_tecnicos CHECK (jsonb_typeof(detalhes_tecnicos) = 'object');

-- 7. ON DELETE: o que acontece com quem aponta quando o apontado é apagado.
--    Para mudar uma FK: apaga a regra antiga (nome que o BD4 deu sozinho) e cria de novo.
--    CASCADE só onde a linha é PARTE do dono e não faz sentido sem ele.

-- 7a. Telefone é parte do usuário (multivalorado do BD2): sai junto.
ALTER TABLE telefone_usuario
    DROP CONSTRAINT telefone_usuario_id_usuario_fkey;
ALTER TABLE telefone_usuario
    ADD CONSTRAINT telefone_usuario_id_usuario_fkey
    FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario) ON DELETE CASCADE;

-- 7b. Andamento é entidade fraca do chamado: sai junto.
ALTER TABLE andamento
    DROP CONSTRAINT andamento_numero_chamado_fkey;
ALTER TABLE andamento
    ADD CONSTRAINT andamento_numero_chamado_fkey
    FOREIGN KEY (numero_chamado) REFERENCES chamado (numero) ON DELETE CASCADE;

-- 7c. As associativas: o par só existe enquanto o chamado existe.
ALTER TABLE chamado_equipamento
    DROP CONSTRAINT chamado_equipamento_numero_chamado_fkey;
ALTER TABLE chamado_equipamento
    ADD CONSTRAINT chamado_equipamento_numero_chamado_fkey
    FOREIGN KEY (numero_chamado) REFERENCES chamado (numero) ON DELETE CASCADE;
ALTER TABLE chamado_tecnico
    DROP CONSTRAINT chamado_tecnico_numero_chamado_fkey;
ALTER TABLE chamado_tecnico
    ADD CONSTRAINT chamado_tecnico_numero_chamado_fkey
    FOREIGN KEY (numero_chamado) REFERENCES chamado (numero) ON DELETE CASCADE;

-- 7d. Usuário com chamado NÃO some: o histórico é da escola. RESTRICT escrito,
--     para quem ler o script saber que foi decisão (sem nada, o banco já recusa).
ALTER TABLE chamado
    DROP CONSTRAINT chamado_id_usuario_fkey;
ALTER TABLE chamado
    ADD CONSTRAINT chamado_id_usuario_fkey
    FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario) ON DELETE RESTRICT;

COMMIT;
