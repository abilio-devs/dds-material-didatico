-- A mudança. Ou acontece inteira, ou não acontece.
BEGIN;

-- Como a casa nova estava antes. É com isto que se volta.
DROP TABLE IF EXISTS chegada.antes;
CREATE TABLE chegada.antes AS SELECT * FROM nova.chamado;

-- 1. A casa nova só tem dados inventados, e eles ocupam os números 1 e 2.
DELETE FROM nova.chamado;

-- 2. Os chamados. Esta é a primeira tentativa. Rode, conte e desconfie.
INSERT INTO nova.chamado (numero, sala, problema, prioridade, aberto_em, situacao, atendido_por)
SELECT c.numero, c.sala, c.problema, c.prioridade, c.aberto_em, c.situacao, k.id
FROM chegada.chamado c
JOIN chegada.de_para d ON d.matricula = c.tecnico
JOIN nova.conta k ON k.usuario = d.usuario
WHERE c.problema NOT LIKE '[VALIDAÇÃO]%';

-- 3. O arquivo morto: o que não tem lugar na 2.0 fica guardado inteiro, com prazo. Escreva o INSERT no Passo 6.
CREATE TABLE IF NOT EXISTS nova.chamado_antigo (
    numero INTEGER PRIMARY KEY, dados JSONB NOT NULL, comentarios JSONB NOT NULL, guardar_ate DATE NOT NULL);

-- 4. O contador. Escreva no Passo 6.

SELECT (SELECT count(*) FROM chegada.chamado) AS na_mala, (SELECT count(*) FROM nova.chamado) AS na_nova;
ROLLBACK;  -- ensaio. Troque por COMMIT só quando a contagem fechar.
