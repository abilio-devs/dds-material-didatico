-- Um banco de treino, mal preparado de propósito. Tudo é inventado.
-- Rode no projeto do Neon em que você ESTUDA, e nunca no do piloto.
DROP SCHEMA IF EXISTS treino CASCADE;
CREATE SCHEMA treino;
SET search_path TO treino;

CREATE SEQUENCE numero_chamado;
CREATE TABLE tecnico (matricula TEXT PRIMARY KEY, nome TEXT NOT NULL);
CREATE TABLE chamado (
    numero INTEGER PRIMARY KEY, tipo TEXT, sala TEXT, problema TEXT, prioridade TEXT, aberto_em TIMESTAMP,
    situacao TEXT, tecnico TEXT, resolvido_em TIMESTAMP, fechado_em TIMESTAMP, patrimonio TEXT, aparelho TEXT,
    espera_peca BOOLEAN DEFAULT FALSE, aula TIMESTAMP, autorizado BOOLEAN DEFAULT FALSE);
CREATE TABLE comentario (id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, chamado INTEGER, autor TEXT, texto TEXT);

INSERT INTO tecnico VALUES ('T03', 'Carla'), ('T07', 'Davi');
INSERT INTO chamado (numero, tipo, sala, problema, prioridade, aberto_em, situacao, tecnico, resolvido_em, fechado_em) VALUES
 (1, 'comum', 'Lab 2', 'Sem internet', 'alta', '2027-04-12 08:10', 'FECHADO', 'T03', '2027-04-12 09:00', '2027-04-12 09:30'),
 (2, 'comum', '105', 'O projetor não liga', 'média', '2027-04-12 08:40', 'FECHADO', 'T07', '2027-04-12 13:00', NULL),
 (3, 'comum', 'Secretaria', 'A impressora puxa duas folhas', 'baixa', '2027-04-12 10:05', 'EM_ATENDIMENTO', 'T09', NULL, NULL),
 (4, 'comum', '107', 'Tomada solta', 'média', '2027-04-13 07:50', 'RESOLVIDO', 'T03', '2027-04-12 11:20', NULL),
 (5, 'comum', 'Lab 1', 'Um teclado sem a letra A', 'media', '2027-04-13 09:15', 'ABERTO', NULL, NULL, NULL),
 (6, 'comum', 'Biblioteca', 'O leitor de código não apita', 'média', '2027-04-13 09:40', 'ABERTO', NULL, NULL, NULL),
 (7, 'comum', '201', 'A tela do projetor não desce', 'baixa', '2027-04-13 10:30', 'FECHADO', 'T07', '2027-04-14 08:00', '2027-04-14 08:20'),
 (8, 'comum', 'Lab 2', 'O som não sai na caixa', 'baixa', '2027-04-14 07:30', 'ABERTO', NULL, NULL, NULL),
 (9, 'comum', '203', 'O ventilador faz barulho', 'baixa', '2027-04-14 08:15', 'ABERTO', NULL, NULL, NULL);
INSERT INTO comentario (chamado, autor, texto) VALUES (1, 'Carla', 'Cabo trocado'), (12, 'Davi', 'Levei para a bancada');
SELECT nextval('numero_chamado') FROM generate_series(1, 6);
