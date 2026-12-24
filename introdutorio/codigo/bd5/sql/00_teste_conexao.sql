-- O menor teste possível: se voltar 1, está conectado.
SELECT 1;
-- Qual banco, qual usuário e qual versão do PostgreSQL.
SELECT current_database() AS banco, current_user AS usuario, version() AS versao;
