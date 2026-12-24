-- Só para o conferidor (capítulo BD12). Ele monta o banco do livro num esquema de rascunho,
-- e o tipo vector mora no esquema public, onde o CREATE EXTENSION o instalou.
-- Este comando põe o public no caminho, DEPOIS do rascunho, só até o fim da transação.
SELECT set_config('search_path', current_schema() || ', public', true);
