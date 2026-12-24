-- Lista, exercício 7: procure a leitura que quebra as regras. Depois apague só ela.
SET search_path TO estacao;
SELECT * FROM leitura
WHERE temp_c NOT BETWEEN -40 AND 80 OR umid_pct NOT BETWEEN 0 AND 100
   OR luz_pct NOT BETWEEN 0 AND 100 OR t_s < 0;
-- Achou? Apague só ela (DELETE é do BD6). Troque o ? pelo t_s que apareceu:
-- DELETE FROM leitura WHERE sessao = '2027-10-05-lab2' AND t_s = ?;
