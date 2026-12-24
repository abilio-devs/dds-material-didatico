-- Apaga os perfis e as pessoas do 08_permissoes.sql, para rodar o script de novo do zero.
-- Rode como o dono do banco. Só funciona se os papéis existem (rode uma vez e pronto).
-- Primeiro tira todas as permissões dos perfis (DROP OWNED BY), depois apaga os papéis:
-- o banco não deixa apagar um papel que ainda tem permissão em alguma tabela.
DROP OWNED BY atendente_role, tecnico_role, gestor_role;
DROP ROLE rita_lopes, ana_souza, jonas_pires, app_chamados;
DROP ROLE atendente_role, tecnico_role, gestor_role;
