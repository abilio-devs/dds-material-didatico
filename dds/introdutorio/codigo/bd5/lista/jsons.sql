-- Lista, exercício 1. Antes de rodar, marque no caderno: válido ou recusado?
-- Depois rode UMA LINHA DE CADA VEZ. O ::jsonb faz o banco conferir o texto como JSON.
SELECT '{"sistema": "Excel"}'::jsonb;                            -- a
SELECT '{"sistema": "Excel",}'::jsonb;                           -- b
SELECT '{sistema: "Excel"}'::jsonb;                              -- c
SELECT '{"sistema": "Excel", "versao": "2021"}'::jsonb;          -- d
SELECT '{"testes": ["tomada", "cabo hdmi"]}'::jsonb;             -- e
SELECT '{"garantia": False}'::jsonb;                             -- f
SELECT '{"maquinas_afetadas": "30"}'::jsonb;                     -- g
SELECT '{"switch": {"andar": 1, "porta": 12}}'::jsonb;           -- h
