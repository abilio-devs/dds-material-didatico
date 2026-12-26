CREATE SCHEMA girias;
SET search_path TO girias;
CREATE TABLE giria (palavra TEXT PRIMARY KEY, sentido TEXT NOT NULL);
INSERT INTO giria (palavra, sentido) VALUES
    ('mó', 'muito'), ('Moscar', 'ficar distraído'), ('dar mole', 'facilitar demais'),
    ('100%', 'muito bom'), ('pagar mico', 'passar vergonha'), ('d''hora', 'muito legal');
