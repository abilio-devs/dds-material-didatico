-- Lista, exercício 12: três chamados que chegaram SEM o detalhe técnico.
-- Rode depois do 05_jsonb_detalhes.sql e antes dos UPDATE que o seu gerar_update.py imprimir.
-- Os números 901, 902 e 903 são fixos SÓ neste exercício, para o fichas.json saber quem é quem:
-- o OVERRIDING SYSTEM VALUE força o número do IDENTITY. No dia a dia, não force (o BD6 explica).
-- Categorias: 5 = periférico (hardware), 6 = acesso e senha (software), 2 = rede.
INSERT INTO chamado (numero, descricao, sala, nivel_prioridade, data_abertura, id_usuario, id_categoria)
OVERRIDING SYSTEM VALUE VALUES
    (901, 'Teclado falhando',            '204',         'baixa', '2026-12-18 14:00', 1, 5),
    (902, 'Planilha da secretaria não abre', 'Secretaria', 'média', '2026-12-18 14:30', 4, 6),
    (903, 'Computador da mesa 3 sem rede',   '204',         'média', '2026-12-18 15:10', 2, 2);
