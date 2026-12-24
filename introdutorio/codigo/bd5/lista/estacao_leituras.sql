-- Seis leituras do leituras.csv do EL10 (sessão inventada). Rode depois do estacao_bd4.sql.
-- Uma delas veio de um sensor com defeito. As seis entram: a tabela do BD4 ainda não tem CHECK.
SET search_path TO estacao;
INSERT INTO leitura VALUES ('2027-10-05-lab2',  0, 25.4,  58.0, 71, '0', '0');
INSERT INTO leitura VALUES ('2027-10-05-lab2',  5, 27.1,  58.5, 70, '0', '0');
INSERT INTO leitura VALUES ('2027-10-05-lab2', 10, 28.3,  59.0, 70, '1', '1');
INSERT INTO leitura VALUES ('2027-10-05-lab2', 15, 28.9, 140.0, 70, '1', '1');   -- umidade 140%?
INSERT INTO leitura VALUES ('2027-10-05-lab2', 20, 28.6,  59.4, 69, '1', '1');
INSERT INTO leitura VALUES ('2027-10-05-lab2', 25, 27.8,  59.1, 69, '1', '0');
SELECT count(*) AS leituras FROM leitura;
