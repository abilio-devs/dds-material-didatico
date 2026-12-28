-- Lista 8: quatro leituras do leituras.csv do EL10 (sessão inventada). Rode depois de criar
-- a tabela leitura no esquema estacao. As três primeiras devem entrar; a quarta, não.
SET search_path TO estacao;
INSERT INTO leitura VALUES ('2027-10-05-lab2', 0, 25.4, 58.0, 71, '0', '0');
INSERT INTO leitura VALUES ('2027-10-05-lab2', 5, 27.1, 58.5, 70, '0', '0');
INSERT INTO leitura VALUES ('2027-10-05-lab2', 10, 28.3, 59.0, 70, '1', '1');
-- Sensor com defeito mandou 1234.5 °C: o tipo certo recusa.
INSERT INTO leitura VALUES ('2027-10-05-lab2', 15, 1234.5, 59.2, 70, '1', '1');
SELECT * FROM leitura;
