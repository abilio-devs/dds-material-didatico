-- O correio elegante. Nomes e recados inventados. Cada bilhete só abre com o código dele.
CREATE SCHEMA correio;
SET search_path TO correio;
CREATE TABLE bilhete (codigo TEXT PRIMARY KEY, para TEXT NOT NULL, texto TEXT NOT NULL);
INSERT INTO bilhete (codigo, para, texto) VALUES
    ('MILHO22', 'Lia', 'Guarda uma dança para mim?'),
    ('PIPOCA7', 'Caio', 'Seu chapéu ficou na barraca da pesca.'),
    ('CANJICA', 'Rosa', 'A quadrilha começa às 18h. Não atrasa!'),
    ('BALAO31', 'Ivo', 'Fui eu que troquei as bandeirinhas. Segredo!');
