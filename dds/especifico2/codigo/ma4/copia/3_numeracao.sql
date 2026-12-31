-- O contador de cada tabela volta a andar a partir do maior número que chegou.
SELECT setval(pg_get_serial_sequence('v2.chamado', 'numero'), coalesce((SELECT max(numero) FROM v2.chamado), 0) + 1, false),
       setval(pg_get_serial_sequence('v2.passo', 'id'), coalesce((SELECT max(id) FROM v2.passo), 0) + 1, false),
       setval(pg_get_serial_sequence('v2.conta', 'id'), coalesce((SELECT max(id) FROM v2.conta), 0) + 1, false),
       setval(pg_get_serial_sequence('v2.aparelho', 'id'), coalesce((SELECT max(id) FROM v2.aparelho), 0) + 1, false);
