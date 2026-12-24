-- Lista de prática do BD8, exercícios 7 a 10, e Para casa (Tarefa 2, item 3): permissões.
-- Rode no SEU banco (Alt+X ou um comando por vez), como o dono, DEPOIS do 08_views.sql,
-- do 08_permissoes.sql e das views dos exercícios 2 e 4 do respostas.sql.
-- Confira cada perfil com:
--     python conferir_permissoes.py --perfil nome_do_perfil
-- O conferidor testa o que o perfil pode e o que ele NÃO pode, e desfaz tudo no fim.
-- SENHA NÃO ENTRA NESTE ARQUIVO: defina no DBeaver e feche a aba sem salvar.

-- exercício 7: auditor_role (só as quatro views de relatório)


-- exercício 8: o estagiário que recebeu tudo. Rode estas três linhas primeiro:
CREATE ROLE estagiario_role NOLOGIN;
GRANT estagiario_role TO CURRENT_USER;
GRANT ALL ON chamado, usuario TO estagiario_role;
-- agora, deixe o perfil só com o que o trabalho exige (ler os chamados):


-- exercício 9: triagem_role (lê chamados e categorias; muda só categoria e prioridade)


-- exercício 10: bruno_dias (técnico T-014), com LOGIN, no perfil certo


-- Para casa, Tarefa 2, item 3: painel_role (a TV do corredor: só a vw_prazo_estourado)

