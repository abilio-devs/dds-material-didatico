-- Views do help desk (capítulo BD8): as consultas que mais se repetem, guardadas com nome.
-- Rode inteiro (Alt+X no DBeaver) DEPOIS do 04, do 05 e do 06. Pode rodar de novo:
-- o CREATE OR REPLACE troca a consulta e mantém o nome (e as permissões).
-- Uma view não guarda dados: cada SELECT nela roda a consulta de novo, com os dados de agora.
-- Nome: vw_ na frente, para quem lê saber que é view e não tabela.

-- V1. A fila: chamados ainda não fechados, com quem abriu, a prioridade, o prazo
--     e o limite (abertura + prazo em horas). Sem ORDER BY: quem consulta escolhe a ordem.
CREATE OR REPLACE VIEW vw_fila_abertos AS
SELECT c.numero,
       c.descricao,
       c.sala,
       c.status,
       c.nivel_prioridade,
       p.prazo,
       c.data_abertura,
       c.data_abertura + p.prazo * INTERVAL '1 hour' AS limite,
       u.nome AS usuario
FROM chamado c
JOIN prioridade p ON p.nivel = c.nivel_prioridade
JOIN usuario u ON u.id_usuario = c.id_usuario
WHERE c.status <> 'fechado';

-- V2. Prazo estourado: os chamados da fila cujo limite já passou, e há quanto tempo.
--     Uma view pode ler outra view. O CURRENT_TIMESTAMP é o relógio do servidor na hora
--     do SELECT: o resultado muda sozinho com o tempo.
CREATE OR REPLACE VIEW vw_prazo_estourado AS
SELECT numero,
       descricao,
       sala,
       nivel_prioridade,
       limite,
       date_trunc('minute', CURRENT_TIMESTAMP - limite) AS atraso
FROM vw_fila_abertos
WHERE limite < CURRENT_TIMESTAMP;

-- V3. O relatório por técnico do BD7 (R1 do 07_relatorios.sql), agora com nome.
CREATE OR REPLACE VIEW vw_chamados_por_tecnico AS
SELECT t.nome AS tecnico,
       count(c.numero) AS atendimentos,
       count(c.numero) FILTER (WHERE c.status = 'em atendimento') AS em_andamento,
       round(avg(extract(epoch FROM c.data_fechamento - c.data_abertura) / 3600), 1) AS horas_media
FROM tecnico t
LEFT JOIN chamado_tecnico ct ON ct.matricula_tecnico = t.matricula
LEFT JOIN chamado c ON c.numero = ct.numero_chamado
GROUP BY t.matricula, t.nome;

-- V4. Usuário sem o contato: quem precisa saber QUEM abriu, mas não precisa falar com a pessoa
--     (técnico, relatório). E-mail e telefone ficam de fora (LGPD: necessidade).
CREATE OR REPLACE VIEW vw_usuario_publico AS
SELECT id_usuario, nome, setor
FROM usuario;

-- V5. Usuário com o contato: só para quem precisa ligar ou escrever para a pessoa (o balcão).
--     Os telefones (tabela telefone_usuario) viram um texto só, separados por vírgula.
CREATE OR REPLACE VIEW vw_contato_usuario AS
SELECT u.id_usuario,
       u.nome,
       u.setor,
       u.email,
       string_agg(tu.telefone, ', ' ORDER BY tu.telefone) AS telefones
FROM usuario u
LEFT JOIN telefone_usuario tu ON tu.id_usuario = u.id_usuario
GROUP BY u.id_usuario, u.nome, u.setor, u.email;
