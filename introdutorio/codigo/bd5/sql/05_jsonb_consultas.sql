-- Consultas para ver o JSONB funcionando. Rode uma de cada vez (Ctrl+Enter).
-- O SELECT completo (WHERE, ORDER BY, JOIN) é do BD6 e do BD7: aqui, só o necessário.
-- O ORDER BY numero do fim só põe as linhas em ordem de número.

-- 0. O banco confere o JSON sem tabela nenhuma: o ::jsonb converte o texto em JSONB.
SELECT '{"sistema": "Excel", "versao": "2021"}'::jsonb;
SELECT '{"sistema": "Excel", "versao": "2016", "versao": "2021"}'::jsonb;   -- o B arruma: ordem e chave repetida

-- 1. O detalhe técnico de cada chamado (o 6 não tem: vazio).
SELECT numero, id_categoria, detalhes_tecnicos FROM chamado ORDER BY numero;

-- 2. ->> tira UM valor, como texto (como dicionario["chave"] no Python): os chamados de software.
SELECT numero, detalhes_tecnicos ->> 'sistema' AS sistema, detalhes_tecnicos ->> 'mensagem_erro' AS erro
FROM chamado WHERE id_categoria = 6 ORDER BY numero;

-- 3. -> tira o valor como JSON (serve para entrar em lista ou objeto de dentro): os chamados de rede.
SELECT numero, detalhes_tecnicos ->> 'ponto' AS ponto, detalhes_tecnicos -> 'switch' ->> 'porta' AS porta
FROM chamado WHERE id_categoria = 2 ORDER BY numero;

-- 4. @> pergunta "contém?": os chamados de equipamento na garantia.
SELECT numero, descricao FROM chamado WHERE detalhes_tecnicos @> '{"garantia": true}';

-- 5. @> também procura dentro de lista: os chamados em que o técnico já testou a tomada.
SELECT numero, descricao FROM chamado WHERE detalhes_tecnicos @> '{"testes": ["tomada"]}' ORDER BY numero;

-- 6. CUIDADO: ->> devolve TEXTO. Comparar texto com texto dá a ordem do dicionário:
--    '30' e '12' vêm antes de '8' (o 3 e o 1 vêm antes do 8), e eles somem.
SELECT numero, detalhes_tecnicos ->> 'maquinas_afetadas' AS maquinas FROM chamado
WHERE detalhes_tecnicos ->> 'maquinas_afetadas' >= '8' ORDER BY numero;

-- 7. Certo: converter para número com ::int antes de comparar.
SELECT numero, (detalhes_tecnicos ->> 'maquinas_afetadas')::int AS maquinas FROM chamado
WHERE (detalhes_tecnicos ->> 'maquinas_afetadas')::int >= 8 ORDER BY numero;

-- 8. Chave que não existe não é erro: volta vazio (NULL).
SELECT numero, descricao, detalhes_tecnicos ->> 'sistema' AS sistema FROM chamado
WHERE numero IN (1, 5) ORDER BY numero;
