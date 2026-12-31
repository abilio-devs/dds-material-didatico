-- Confere os dados guardados. Só lê: não há INSERT, UPDATE nem DELETE aqui.
-- No banco de treino, use treino. No do piloto, troque por app.
SET search_path TO treino;

-- 1. Quantos são? Compare com o papel de quem instalou. No treino, o recibo diz: 10 chamados.
SELECT count(*) AS chamados FROM chamado;

-- 2. O próximo número está livre? O próximo precisa ser maior do que o maior que já existe.
SELECT (SELECT last_value FROM numero_chamado) AS ultimo_entregue, max(numero) AS maior_usado FROM chamado;

-- 3. Alguma prioridade fora das três que existem? Escreva.

-- 4. Algum chamado fechado sem a hora do fechamento? Escreva.

-- 5. Algum chamado resolvido antes de ter sido aberto? Escreva.

-- 6. Algum chamado com um técnico que não existe? Escreva. Dica: LEFT JOIN, e procure o que ficou vazio.

-- 7. Algum comentário de um chamado que não existe? Escreva.
