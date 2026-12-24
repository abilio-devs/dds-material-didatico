-- Perfis de acesso do help desk (capítulo BD8): quem pode o quê.
-- Rode inteiro UMA VEZ, conectado como o dono do banco (no Neon, neondb_owner), DEPOIS do
-- 08_views.sql. Para rodar de novo do zero, rode antes o 08_apagar_perfis.sql.
-- Regra do projeto: permissão vai no PERFIL (papel de grupo, sem login); a PESSOA entra no
-- perfil e herda o que ele pode. Cada perfil recebe só o que o trabalho exige (menor privilégio).
-- SENHA NÃO ENTRA NESTE ARQUIVO (ele vai para o GitHub). Veja o passo 4 no fim.

-- 1. Os perfis (papéis de grupo). Sem LOGIN: ninguém entra no banco "como atendente".
CREATE ROLE atendente_role NOLOGIN;
CREATE ROLE tecnico_role NOLOGIN;
CREATE ROLE gestor_role NOLOGIN;

-- No PostgreSQL 16 em diante (e no Neon), quem cria um papel ganha o direito de administrá-lo,
-- mas não o de "vestir" o papel com SET ROLE. Para testar os perfis, o dono entra neles:
GRANT atendente_role, tecnico_role, gestor_role TO CURRENT_USER;

-- 2. O que cada perfil pode

-- 2a. Atendente (balcão): procura o usuário e fala com ele, abre chamado e vê a fila.
--     Abre chamado só com as quatro colunas que o balcão preenche: status, fechamento,
--     categoria e detalhes técnicos são do técnico. O SELECT (numero) é para o RETURNING numero.
GRANT SELECT ON vw_contato_usuario, vw_fila_abertos, prioridade TO atendente_role;
GRANT INSERT (descricao, sala, nivel_prioridade, id_usuario) ON chamado TO atendente_role;
GRANT SELECT (numero) ON chamado TO atendente_role;

-- 2b. Técnico: lê os chamados e o que precisa para atendê-los, faz a triagem, muda o status,
--     fecha, registra andamento e se coloca no chamado. Vê QUEM abriu (vw_usuario_publico),
--     mas não o e-mail nem o telefone. Dos colegas, vê matrícula e nome (não o e-mail).
GRANT SELECT ON chamado, categoria, prioridade, chamado_tecnico, andamento,
                equipamento, chamado_equipamento, vw_usuario_publico, vw_fila_abertos
      TO tecnico_role;
GRANT SELECT (matricula, nome) ON tecnico TO tecnico_role;
GRANT UPDATE (status, data_fechamento, id_categoria, detalhes_tecnicos) ON chamado TO tecnico_role;
GRANT INSERT ON andamento, chamado_tecnico TO tecnico_role;

-- 2c. Gestor (coordenação): só os relatórios, sem nome nem contato de quem abriu.
GRANT SELECT ON vw_chamados_por_tecnico, vw_prazo_estourado TO gestor_role;

-- Ninguém recebe DELETE: chamado não se apaga (o histórico é da escola, BD5).

-- 3. As pessoas (papéis com LOGIN), cada uma no seu perfil. Uma pessoa, um login.
CREATE ROLE rita_lopes LOGIN;        -- atendente do balcão
CREATE ROLE ana_souza LOGIN;         -- técnica (T-011)
CREATE ROLE jonas_pires LOGIN;       -- coordenador
CREATE ROLE app_chamados LOGIN;      -- o programa chamados_bd.py (BD7), que fica no balcão
GRANT atendente_role TO rita_lopes, app_chamados;
GRANT tecnico_role TO ana_souza;
GRANT gestor_role TO jonas_pires;

-- 4. Senhas: NUNCA aqui. Gere uma senha forte no terminal:
--        python -c "import secrets; print(secrets.token_urlsafe(16))"
--    e rode no DBeaver, SEM SALVAR no arquivo (uma vez para cada pessoa):
--        ALTER ROLE ana_souza PASSWORD 'Senha@Exemplo';
--    'Senha@Exemplo' é só o MARCADOR do lugar da senha: troque pela senha gerada.
--    No Neon ele NÃO funcionaria: a senha precisa de 60 bits de entropia (12+ caracteres,
--    minúscula, maiúscula, número e símbolo, sem sequência nem palavra); ele tem 10
--    caracteres, nenhum número e duas palavras previsíveis.
--    A senha vai para a pessoa por um canal seguro (pessoalmente, ou ela mesma troca).
