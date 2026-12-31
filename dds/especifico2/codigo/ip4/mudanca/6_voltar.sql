-- A volta. Rode a primeira consulta sozinha. Se ela mostrar alguma linha, PARE:
-- alguém já usou a casa nova, e voltar agora apagaria o pedido dessa pessoa.
SELECT n.* FROM nova.chamado n LEFT JOIN chegada.chamado c ON c.numero = n.numero WHERE c.numero IS NULL;

BEGIN;
DELETE FROM nova.chamado;
INSERT INTO nova.chamado SELECT * FROM chegada.antes;
DROP TABLE nova.chamado_antigo;
SELECT setval(pg_get_serial_sequence('nova.chamado', 'numero'), (SELECT max(numero) FROM nova.chamado));
SELECT count(*) AS como_antes FROM nova.chamado;
COMMIT;
