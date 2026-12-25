-- Help desk completo: as dez tabelas, as regras do banco e os chamados de exemplo.
-- Pessoas, e-mails e chamados são inventados. Rode com: python montar_banco.py

-- Help desk do laboratório: as 10 tabelas.
-- Ordem: primeiro as tabelas que só são apontadas, depois as que têm FK.

-- 1. Tabelas sem FK (o lado "um" de cada relacionamento)

-- Quem abre chamado. O id é gerado pelo banco: ninguém digita.
CREATE TABLE usuario (
    id_usuario INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    email      VARCHAR(120) NOT NULL,
    setor      VARCHAR(50)              -- opcional: visitante e terceirizado não têm setor
);

-- A matrícula já existe na escola (T-014): quem cadastra digita, por isso não é IDENTITY.
CREATE TABLE tecnico (
    matricula VARCHAR(10)  PRIMARY KEY,
    nome      VARCHAR(100) NOT NULL,
    email     VARCHAR(120) NOT NULL
);

CREATE TABLE categoria (
    id_categoria INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome         VARCHAR(50) NOT NULL
);

-- O prazo de cada prioridade, em horas.
CREATE TABLE prioridade (
    nivel VARCHAR(10) PRIMARY KEY,      -- alta, média, baixa
    prazo INTEGER     NOT NULL          -- em horas: alta = 2, média = 24, baixa = 120
);

-- O patrimônio vem na etiqueta (PAT-0311): é texto, não número.
CREATE TABLE equipamento (
    patrimonio VARCHAR(10) PRIMARY KEY,
    tipo       VARCHAR(40) NOT NULL,
    sala       VARCHAR(20)              -- opcional: notebook do carrinho não tem sala fixa
);

-- 2. Tabelas com FK (cada uma depois das tabelas para onde aponta)

-- Um telefone por linha.
CREATE TABLE telefone_usuario (
    id_usuario INTEGER     REFERENCES usuario (id_usuario),
    telefone   VARCHAR(20),             -- texto: tem parênteses, traço e zero à esquerda
    PRIMARY KEY (id_usuario, telefone)
);

CREATE TABLE chamado (
    numero           INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    descricao        TEXT        NOT NULL,
    sala             VARCHAR(20) NOT NULL,
    nivel_prioridade VARCHAR(10) NOT NULL REFERENCES prioridade (nivel),
    status           VARCHAR(20) NOT NULL DEFAULT 'aberto',
    -- TIMESTAMP, e não DATE: o prazo da prioridade alta é de 2 horas
    data_abertura    TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario       INTEGER     NOT NULL REFERENCES usuario (id_usuario),
    id_categoria     INTEGER     REFERENCES categoria (id_categoria)  -- vazio até a triagem
);

-- Associativa do N:N chamado-equipamento: a PK é o par.
CREATE TABLE chamado_equipamento (
    numero_chamado         INTEGER     REFERENCES chamado (numero),
    patrimonio_equipamento VARCHAR(10) REFERENCES equipamento (patrimonio),
    observacao             TEXT,        -- opcional: o técnico escreve depois
    PRIMARY KEY (numero_chamado, patrimonio_equipamento)
);

-- Associativa do N:N chamado-técnico.
CREATE TABLE chamado_tecnico (
    numero_chamado    INTEGER     REFERENCES chamado (numero),
    matricula_tecnico VARCHAR(10) REFERENCES tecnico (matricula),
    data_atendimento  DATE        NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (numero_chamado, matricula_tecnico)
);

-- Entidade fraca: a sequência só é única dentro do chamado.
CREATE TABLE andamento (
    numero_chamado INTEGER   REFERENCES chamado (numero),
    sequencia      INTEGER,
    data_hora      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    texto          TEXT      NOT NULL,
    PRIMARY KEY (numero_chamado, sequencia)
);

-- As regras do banco: o que ele recusa.
-- Roda UMA VEZ, por cima das tabelas do 04_criar_tabelas.sql, com ou sem dados.
-- Tudo entre BEGIN e COMMIT: se um comando falhar, nada muda (tudo ou nada).
-- Antes, rode o 05_procurar_problemas.sql: dado velho que quebra a regra trava a migração.
-- Nomes das regras: ck_ = CHECK, uq_ = UNIQUE, depois a tabela e a coluna.

BEGIN;

-- 1. CHECK: prazo só positivo.
ALTER TABLE prioridade
    ADD CONSTRAINT ck_prioridade_prazo CHECK (prazo > 0);

-- 2. CHECK: status só da lista que a equipe combinou.
ALTER TABLE chamado
    ADD CONSTRAINT ck_chamado_status
    CHECK (status IN ('aberto', 'em atendimento', 'fechado'));

-- 3. ALTER TYPE + UNIQUE: e-mail cabe até 254 caracteres (o máximo que um e-mail
--    pode ter) e não se repete. 120 letras cortariam e-mails longos.
ALTER TABLE usuario
    ALTER COLUMN email TYPE VARCHAR(254);
ALTER TABLE usuario
    ADD CONSTRAINT uq_usuario_email UNIQUE (email);
ALTER TABLE tecnico
    ALTER COLUMN email TYPE VARCHAR(254);
ALTER TABLE tecnico
    ADD CONSTRAINT uq_tecnico_email UNIQUE (email);

-- 4. Categoria padronizada: sempre minúscula, sem espaço sobrando, e sem repetir.
--    Só o UNIQUE deixaria passar 'rede' e 'Rede' (para o banco, são textos diferentes).
ALTER TABLE categoria
    ADD CONSTRAINT ck_categoria_nome CHECK (nome = lower(btrim(nome)));
ALTER TABLE categoria
    ADD CONSTRAINT uq_categoria_nome UNIQUE (nome);

-- 5. ADD COLUMN + CHECK entre duas colunas: quando o chamado foi fechado.
--    Vazio enquanto não fecha; se tiver data, não pode ser antes da abertura.
--    Com a coluna vazia, a conta dá "não sei" (NULL), e o CHECK só recusa o que dá FALSO.
ALTER TABLE chamado
    ADD COLUMN data_fechamento TIMESTAMP;
ALTER TABLE chamado
    ADD CONSTRAINT ck_chamado_fechamento CHECK (data_fechamento >= data_abertura);

-- 6. ADD COLUMN JSONB: o detalhe técnico do chamado, que muda conforme a categoria
--    (hardware: componente, sintoma; rede: ponto, ip, sintoma; software: sistema, versao,
--    mensagem_erro). Sem NOT NULL: chamado sem detalhe técnico pode existir.
--    Se existir, é um objeto { }. O patrimônio NÃO vai aqui: ele já está na chamado_equipamento.
ALTER TABLE chamado
    ADD COLUMN detalhes_tecnicos JSONB;
ALTER TABLE chamado
    ADD CONSTRAINT ck_chamado_detalhes_tecnicos CHECK (jsonb_typeof(detalhes_tecnicos) = 'object');

-- 7. ON DELETE: o que acontece com quem aponta quando o apontado é apagado.
--    Para mudar uma FK: apaga a regra antiga (o nome que o banco deu sozinho) e cria de novo.
--    CASCADE só onde a linha é PARTE do dono e não faz sentido sem ele.

-- 7a. Telefone é parte do usuário : sai junto.
ALTER TABLE telefone_usuario
    DROP CONSTRAINT telefone_usuario_id_usuario_fkey;
ALTER TABLE telefone_usuario
    ADD CONSTRAINT telefone_usuario_id_usuario_fkey
    FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario) ON DELETE CASCADE;

-- 7b. Andamento é entidade fraca do chamado: sai junto.
ALTER TABLE andamento
    DROP CONSTRAINT andamento_numero_chamado_fkey;
ALTER TABLE andamento
    ADD CONSTRAINT andamento_numero_chamado_fkey
    FOREIGN KEY (numero_chamado) REFERENCES chamado (numero) ON DELETE CASCADE;

-- 7c. As associativas: o par só existe enquanto o chamado existe.
ALTER TABLE chamado_equipamento
    DROP CONSTRAINT chamado_equipamento_numero_chamado_fkey;
ALTER TABLE chamado_equipamento
    ADD CONSTRAINT chamado_equipamento_numero_chamado_fkey
    FOREIGN KEY (numero_chamado) REFERENCES chamado (numero) ON DELETE CASCADE;
ALTER TABLE chamado_tecnico
    DROP CONSTRAINT chamado_tecnico_numero_chamado_fkey;
ALTER TABLE chamado_tecnico
    ADD CONSTRAINT chamado_tecnico_numero_chamado_fkey
    FOREIGN KEY (numero_chamado) REFERENCES chamado (numero) ON DELETE CASCADE;

-- 7d. Usuário com chamado NÃO some: o histórico é da escola. RESTRICT escrito,
--     para quem ler o script saber que foi decisão (sem nada, o banco já recusa).
ALTER TABLE chamado
    DROP CONSTRAINT chamado_id_usuario_fkey;
ALTER TABLE chamado
    ADD CONSTRAINT chamado_id_usuario_fkey
    FOREIGN KEY (id_usuario) REFERENCES usuario (id_usuario) ON DELETE RESTRICT;

COMMIT;

-- Carga do banco do help desk: de setembro a dezembro de 2026 no laboratório (dados inventados).
-- Os chamados 25 a 80 chegaram depois (até 18/12/2026; o "hoje" do livro é 21/12/2026).
-- Ordem: primeiro as tabelas que só são apontadas (o lado "um"), depois as que apontam.

BEGIN;

-- 0. Esvazia tudo e zera os números (é um DELETE sem WHERE em dez tabelas: só em script de carga).
TRUNCATE andamento, chamado_tecnico, chamado_equipamento, chamado, telefone_usuario,
         equipamento, prioridade, categoria, tecnico, usuario RESTART IDENTITY;

-- 1. Tabelas sem FK
INSERT INTO prioridade (nivel, prazo) VALUES
    ('alta', 2),
    ('média', 24),
    ('baixa', 120);

INSERT INTO categoria (nome) VALUES        -- id 1 a 7, na ordem
    ('computador'),
    ('rede'),
    ('impressora'),
    ('projetor e som'),
    ('periférico'),
    ('acesso e senha'),
    ('software');

INSERT INTO usuario (nome, email, setor) VALUES   -- id 1 a 15, na ordem
    ('Caio Nunes',      'caio.nunes@example.com',      'Professores'),
    ('Denise Lopes',    'denise.lopes@example.com',    'Professores'),
    ('Jonas Pires',     'jonas.pires@example.com',     'Coordenação'),
    ('Rui Gomes',       'rui.gomes@example.com',       'Secretaria'),
    ('Marta Reis',      'marta.reis@example.com',      'Biblioteca'),
    ('Lia Prado',       'lia.prado@example.com',       'Coordenação'),
    ('Paulo Teixeira',  'paulo.teixeira@example.com',  'Professores'),
    ('Sônia Araújo',    'sonia.araujo@example.com',    'Secretaria'),
    ('Hugo Martins',    'hugo.martins@example.com',    NULL),          -- visitante: sem setor
    ('Vera Campos',     'vera.campos@example.com',     'Professores'),
    ('Otávio Rocha',    'otavio.rocha@example.com',    'Professores'),
    ('Beatriz Lima',    'beatriz.lima@example.com',    'Professores'),
    ('Renata Alves',    'renata.alves@example.com',    'Secretaria'),
    ('Igor Mendes',     'igor.mendes@example.com',     'Biblioteca'),
    ('Carolina Duarte', 'carolina.duarte@example.com', 'Coordenação');

INSERT INTO tecnico (matricula, nome, email) VALUES
    ('T-011', 'Ana Souza',       'ana.souza@example.com'),
    ('T-014', 'Bruno Dias',      'bruno.dias@example.com'),
    ('T-020', 'Carla Mota',      'carla.mota@example.com'),
    ('T-023', 'Diego Ramos',     'diego.ramos@example.com'),
    ('T-027', 'Elaine Freitas',  'elaine.freitas@example.com'),
    ('T-031', 'Fábio Lima',      'fabio.lima@example.com'),
    ('T-035', 'Gisele Matos',    'gisele.matos@example.com'),     -- chegou agora: nenhum atendimento
    ('T-039', 'Henrique Alves',  'henrique.alves@example.com');   -- entrou em novembro

INSERT INTO equipamento (patrimonio, tipo, sala) VALUES
    ('PAT-0212', 'computador', '204'),
    ('PAT-0213', 'computador', 'Lab 3'),
    ('PAT-0502', 'computador', 'Secretaria'),
    ('PAT-0701', 'notebook',   NULL),          -- carrinho: sem sala fixa
    ('PAT-0702', 'notebook',   NULL),
    ('PAT-0703', 'notebook',   NULL),
    ('PAT-0704', 'notebook',   NULL),
    ('PAT-0501', 'impressora', 'Secretaria'),
    ('PAT-0510', 'impressora', 'Biblioteca'),
    ('PAT-0350', 'projetor',   'Lab 3'),
    ('PAT-0150', 'projetor',   '105'),
    ('PAT-0151', 'projetor',   'Biblioteca'),
    ('PAT-0420', 'roteador',   '105');

-- 2. Tabelas com FK
INSERT INTO telefone_usuario (id_usuario, telefone) VALUES
    (2, '(11) 98765-0002'),
    (3, '(11) 98765-0003'),
    (3, '(11) 3456-0103'),
    (5, '(11) 98765-0005'),
    (6, '(11) 98765-0006'),
    (7, '(11) 98765-0007'),
    (10, '(11) 98765-0010'),
    (11, '(11) 98765-0011'),
    (13, '(11) 98765-0013'),
    (15, '(11) 98765-0015');

-- Os chamados 1 a 80, nesta ordem (o IDENTITY dá o número). Fechado tem data de fechamento;
-- aberto e em atendimento, não. Os três últimos ainda não passaram pela triagem (sem categoria).
-- detalhes_tecnicos: as chaves mudam com a categoria; vazio quando ninguém anotou.
--   hardware (computador, impressora, projetor e som, periférico): componente, sintoma, testes, garantia
--   rede: ponto, ip, sintoma, maquinas_afetadas, switch
--   software (acesso e senha, software): sistema, versao, mensagem_erro
-- O patrimônio não vai no JSON: o equipamento do chamado está na chamado_equipamento.
INSERT INTO chamado (descricao, sala, nivel_prioridade, status, data_abertura, data_fechamento, id_usuario, id_categoria, detalhes_tecnicos) VALUES
    ('Computador 12 não liga', '204', 'média', 'fechado', '2026-09-01 08:10', '2026-09-01 11:40', 1, 1, '{"componente": "fonte", "sintoma": "não liga", "testes": ["tomada", "cabo de força"]}'),  -- 1
    ('Projetor sem imagem', 'Lab 3', 'alta', 'fechado', '2026-09-01 09:30', '2026-09-01 10:50', 2, 4, '{"componente": "lâmpada", "sintoma": "sem imagem", "testes": ["cabo hdmi", "tomada"]}'),  -- 2
    ('Mouse com defeito', '204', 'baixa', 'fechado', '2026-09-02 10:15', '2026-09-04 16:00', 1, 5, NULL),  -- 3
    ('Sem internet na sala inteira', '105', 'alta', 'fechado', '2026-09-03 13:05', '2026-09-03 14:20', 3, 2, '{"ponto": "P-105-01", "sintoma": "sem internet", "maquinas_afetadas": 30, "switch": {"andar": 1, "porta": 12}}'),  -- 4
    ('Impressora atolando papel', 'Secretaria', 'média', 'fechado', '2026-09-04 14:20', '2026-09-08 09:00', 4, 3, '{"componente": "rolo de tração", "sintoma": "atola papel", "testes": ["papel novo"], "garantia": true}'),  -- 5
    ('Teclado sem a tecla Enter', '204', 'baixa', 'fechado', '2026-09-08 07:50', '2026-09-11 15:30', 7, 5, NULL),  -- 6
    ('Senha do aluno expirou', 'Biblioteca', 'média', 'fechado', '2026-09-08 11:00', '2026-09-08 11:25', 5, 6, '{"sistema": "Portal do aluno", "versao": "3.2", "mensagem_erro": "Senha expirada"}'),  -- 7
    ('Caixa de som chiando', 'Lab 3', 'baixa', 'fechado', '2026-09-09 15:40', '2026-09-15 10:00', 2, 4, '{"componente": "caixa de som", "sintoma": "chiado", "testes": ["outro cabo"]}'),  -- 8
    ('Wi-Fi caindo a cada 5 minutos', '105', 'alta', 'fechado', '2026-09-10 08:05', '2026-09-10 12:30', 10, 2, '{"ponto": "AP-105-01", "ip": "10.0.5.1", "sintoma": "cai a cada 5 minutos", "maquinas_afetadas": 28}'),  -- 9
    ('Monitor piscando', 'Lab 3', 'média', 'fechado', '2026-09-11 10:30', '2026-09-14 08:45', 7, 1, '{"componente": "monitor", "sintoma": "pisca", "testes": ["outro cabo de vídeo"]}'),  -- 10
    ('Tela azul ao ligar', '204', 'média', 'fechado', '2026-09-14 09:10', '2026-09-15 10:00', 1, 1, '{"componente": "memória", "sintoma": "tela azul", "testes": ["memtest"]}'),  -- 11
    ('Nenhum computador liga', 'Lab 3', 'alta', 'fechado', '2026-09-15 13:00', '2026-09-15 14:10', 2, 1, '{"componente": "disjuntor", "sintoma": "nada liga", "testes": ["tomada"]}'),  -- 12
    ('Atualizar o navegador', 'Biblioteca', 'baixa', 'fechado', '2026-09-16 10:20', '2026-09-18 17:00', 5, 7, NULL),  -- 13
    ('Cabo de rede solto, sem internet', '204', 'média', 'fechado', '2026-09-17 14:45', '2026-09-18 08:30', 10, 2, '{"ponto": "P-204-02", "sintoma": "sem internet", "maquinas_afetadas": 1}'),  -- 14
    ('Webcam não reconhecida', '105', 'baixa', 'em atendimento', '2026-09-18 08:30', NULL, 3, 5, '{"componente": "webcam", "sintoma": "não reconhecida", "testes": ["outra porta usb"]}'),  -- 15
    ('Antivírus desatualizado', 'Secretaria', 'baixa', 'fechado', '2026-09-21 16:10', '2026-09-24 09:00', 8, 7, '{"sistema": "Antivírus", "versao": "2024", "mensagem_erro": "Definições desatualizadas"}'),  -- 16
    ('Projetor sem som', '105', 'média', 'fechado', '2026-09-22 09:00', '2026-09-22 15:20', 10, 4, '{"componente": "saída de áudio", "sintoma": "sem som", "testes": ["cabo hdmi"]}'),  -- 17
    ('Computador 3 muito lento', 'Lab 3', 'baixa', 'fechado', '2026-09-23 11:30', '2026-09-25 10:00', 7, 1, '{"componente": "disco", "sintoma": "muito lento", "testes": ["limpeza de disco"]}'),  -- 18
    ('Sistema de notas fora do ar', 'Secretaria', 'alta', 'fechado', '2026-09-24 07:40', '2026-09-24 08:50', 4, 7, '{"sistema": "Sistema de notas", "versao": "4.0", "mensagem_erro": "Erro 500"}'),  -- 19
    ('Derramaram água no teclado', '204', 'média', 'fechado', '2026-09-25 10:00', '2026-09-28 11:00', 1, 5, NULL),  -- 20
    ('Impressora sem toner', 'Secretaria', 'alta', 'fechado', '2026-09-28 08:20', '2026-09-28 09:10', 8, 3, '{"componente": "toner", "sintoma": "imprime em branco"}'),  -- 21
    ('Mouse sem fio sem pilha', 'Biblioteca', 'baixa', 'fechado', '2026-09-29 13:30', '2026-09-30 08:00', 5, 5, NULL),  -- 22
    ('Login muito lento', 'Lab 3', 'média', 'fechado', '2026-09-30 09:15', '2026-10-02 16:00', 2, 6, '{"sistema": "Login da rede", "versao": "AD", "mensagem_erro": "Preparando a área de trabalho"}'),  -- 23
    ('Fone de ouvido quebrado', 'Lab 3', 'baixa', 'fechado', '2026-10-01 10:40', '2026-10-05 15:00', 7, 5, NULL),  -- 24
    ('Computador 5 reiniciando sozinho', 'Lab 3', 'média', 'fechado', '2026-10-05 08:20', '2026-10-06 10:00', 7, 1, '{"componente": "memória", "sintoma": "reinicia sozinho", "testes": ["memtest"]}'),  -- 25
    ('Sem internet na secretaria', 'Secretaria', 'alta', 'fechado', '2026-10-06 09:40', '2026-10-06 11:00', 4, 2, '{"ponto": "P-SEC-02", "sintoma": "sem internet", "maquinas_afetadas": 4}'),  -- 26
    ('Impressora manchando a folha', 'Biblioteca', 'baixa', 'fechado', '2026-10-07 13:15', '2026-10-09 15:00', 5, 3, '{"componente": "fusor", "sintoma": "mancha a folha", "testes": ["papel novo", "limpeza"]}'),  -- 27
    ('Senha do professor bloqueada', 'Coordenação', 'média', 'fechado', '2026-10-08 10:00', '2026-10-08 10:40', 11, 6, '{"sistema": "Portal do professor", "versao": "5.0", "mensagem_erro": "Conta bloqueada"}'),  -- 28
    ('Mouse do computador 8 travando', 'Lab 3', 'baixa', 'fechado', '2026-10-09 15:30', '2026-10-13 09:00', 7, 5, NULL),  -- 29
    ('Projetor com imagem tremida', '204', 'média', 'fechado', '2026-10-13 08:10', '2026-10-14 11:30', 1, 4, '{"componente": "cabo vga", "sintoma": "imagem tremida", "testes": ["cabo hdmi"]}'),  -- 30
    ('Excel travando ao abrir planilha', 'Secretaria', 'média', 'fechado', '2026-10-14 11:00', '2026-10-15 09:30', 13, 7, '{"sistema": "Excel", "versao": "2021", "mensagem_erro": "Não está respondendo"}'),  -- 31
    ('Wi-Fi fraco na biblioteca', 'Biblioteca', 'média', 'fechado', '2026-10-15 09:20', '2026-10-16 16:00', 14, 2, '{"ponto": "AP-BIB-01", "ip": "10.0.9.1", "sintoma": "sinal fraco", "maquinas_afetadas": 6}'),  -- 32
    ('Teclado do computador 2 sem acento', '204', 'baixa', 'fechado', '2026-10-16 14:00', '2026-10-20 10:00', 12, 5, NULL),  -- 33
    ('Computador da coordenação não liga', 'Coordenação', 'alta', 'fechado', '2026-10-19 07:45', '2026-10-19 09:00', 3, 1, '{"componente": "fonte", "sintoma": "não liga", "testes": ["tomada", "cabo de força"]}'),  -- 34
    ('Instalar o Scratch no laboratório', 'Lab 3', 'baixa', 'fechado', '2026-10-20 10:30', '2026-10-23 15:00', 10, 7, NULL),  -- 35
    ('Impressora sem conexão com a rede', 'Secretaria', 'alta', 'fechado', '2026-10-21 13:40', '2026-10-21 15:10', 8, 3, '{"componente": "placa de rede", "sintoma": "offline", "testes": ["cabo de rede"], "garantia": true}'),  -- 36
    ('Senha do Wi-Fi trocada sem aviso', 'Coordenação', 'baixa', 'fechado', '2026-10-22 09:00', '2026-10-22 09:30', 15, 2, NULL),  -- 37
    ('Caixa de som do auditório sem som', '105', 'média', 'fechado', '2026-10-23 11:20', '2026-10-27 14:00', 2, 4, '{"componente": "amplificador", "sintoma": "sem som", "testes": ["outro cabo"]}'),  -- 38
    ('Rede caiu no laboratório inteiro', 'Lab 3', 'alta', 'fechado', '2026-10-26 08:00', '2026-10-26 10:20', 7, 2, '{"ponto": "P-LAB3-01", "ip": "10.0.3.1", "sintoma": "sem internet", "maquinas_afetadas": 30, "switch": {"andar": 2, "porta": 1}}'),  -- 39
    ('Monitor sem sinal', '204', 'média', 'fechado', '2026-10-27 14:10', '2026-10-28 08:30', 1, 1, '{"componente": "cabo de vídeo", "sintoma": "sem sinal", "testes": ["outro monitor"]}'),  -- 40
    ('E-mail da biblioteca sem receber', 'Biblioteca', 'média', 'fechado', '2026-10-28 10:00', '2026-10-29 11:00', 5, 6, '{"sistema": "E-mail da escola", "versao": "web", "mensagem_erro": "Caixa cheia"}'),  -- 41
    ('Notebook do carrinho sem som', 'Biblioteca', 'baixa', 'fechado', '2026-10-29 15:00', '2026-11-03 10:00', 14, 1, NULL),  -- 42
    ('Antivírus pedindo licença', 'Secretaria', 'média', 'fechado', '2026-10-30 08:40', '2026-10-30 16:00', 13, 7, '{"sistema": "Antivírus", "versao": "2025", "mensagem_erro": "Licença expirada"}'),  -- 43
    ('Projetor do Lab 3 desligando', 'Lab 3', 'alta', 'fechado', '2026-11-03 09:10', '2026-11-03 11:00', 12, 4, '{"componente": "ventoinha", "sintoma": "desliga sozinho", "testes": ["tomada"]}'),  -- 44
    ('Impressora pedindo papel com a bandeja cheia', 'Secretaria', 'baixa', 'fechado', '2026-11-04 13:20', '2026-11-06 09:00', 4, 3, NULL),  -- 45
    ('Sem acesso ao sistema de notas', 'Coordenação', 'alta', 'fechado', '2026-11-05 10:45', '2026-11-05 11:30', 3, 6, '{"sistema": "Sistema de notas", "versao": "4.0", "mensagem_erro": "Usuário ou senha inválidos"}'),  -- 46
    ('Nobreak da secretaria apitando', 'Secretaria', 'média', 'em atendimento', '2026-11-06 08:15', NULL, 8, 1, '{"componente": "bateria do nobreak", "sintoma": "apita sem parar", "testes": ["tomada"], "garantia": false}'),  -- 47
    ('Cabo de rede da mesa 4 cortado', '204', 'média', 'fechado', '2026-11-09 11:30', '2026-11-10 09:00', 11, 2, '{"ponto": "P-204-04", "sintoma": "sem internet", "maquinas_afetadas": 1}'),  -- 48
    ('Leitor de código de barras sem ler', 'Biblioteca', 'baixa', 'fechado', '2026-11-10 14:00', '2026-11-13 10:00', 5, 5, NULL),  -- 49
    ('Computador 9 com tela azul', 'Lab 3', 'média', 'fechado', '2026-11-11 09:00', '2026-11-12 15:00', 10, 1, '{"componente": "memória", "sintoma": "tela azul", "testes": ["memtest"]}'),  -- 50
    ('Office pedindo ativação', 'Secretaria', 'média', 'fechado', '2026-11-12 10:20', '2026-11-13 09:40', 13, 7, '{"sistema": "Office", "versao": "2021", "mensagem_erro": "Produto não ativado"}'),  -- 51
    ('Webcam da coordenação sem imagem', 'Coordenação', 'baixa', 'aberto', '2026-11-13 15:30', NULL, 15, 5, NULL),  -- 52
    ('Wi-Fi sem senha na sala 105', '105', 'média', 'fechado', '2026-11-16 08:00', '2026-11-16 10:00', 2, 2, '{"ponto": "AP-105-01", "ip": "10.0.5.1", "sintoma": "rede aberta, sem senha"}'),  -- 53
    ('Impressora colorida sem cor', 'Biblioteca', 'média', 'fechado', '2026-11-17 10:10', '2026-11-19 14:00', 14, 3, '{"componente": "cartucho", "sintoma": "imprime sem cor", "testes": ["limpeza"]}'),  -- 54
    ('Projetor do 204 sem foco', '204', 'baixa', 'em atendimento', '2026-11-18 13:00', NULL, 1, 4, '{"componente": "lente", "sintoma": "imagem sem foco", "testes": ["ajuste do foco"]}'),  -- 55
    ('Sistema da biblioteca fora do ar', 'Biblioteca', 'alta', 'fechado', '2026-11-19 09:30', '2026-11-19 11:00', 5, 7, '{"sistema": "Biblioteca Online", "versao": "1.8", "mensagem_erro": "Erro 503"}'),  -- 56
    ('Computador 1 sem teclado', 'Lab 3', 'baixa', 'fechado', '2026-11-23 08:20', '2026-11-24 10:00', 7, 5, NULL),  -- 57
    ('Rede lenta na coordenação', 'Coordenação', 'média', 'fechado', '2026-11-24 11:40', '2026-11-26 16:30', 6, 2, '{"ponto": "P-COO-01", "ip": "10.0.1.20", "sintoma": "lentidão", "maquinas_afetadas": 3}'),  -- 58
    ('Senha do Wi-Fi dos professores', '204', 'baixa', 'fechado', '2026-11-25 14:30', '2026-11-25 15:00', 12, 6, NULL),  -- 59
    ('Impressora da biblioteca sem toner', 'Biblioteca', 'alta', 'fechado', '2026-11-26 09:00', '2026-11-26 10:10', 14, 3, '{"componente": "toner", "sintoma": "imprime em branco"}'),  -- 60
    ('Computador da secretaria lento', 'Secretaria', 'média', 'fechado', '2026-11-27 10:15', '2026-12-01 11:00', 4, 1, '{"componente": "disco", "sintoma": "muito lento", "testes": ["antivírus", "limpeza de disco"]}'),  -- 61
    ('Projetor da biblioteca sem HDMI', 'Biblioteca', 'média', 'fechado', '2026-11-30 08:30', '2026-11-30 14:00', 5, 4, '{"componente": "entrada hdmi", "sintoma": "sem imagem", "testes": ["cabo hdmi", "outro notebook"]}'),  -- 62
    ('Diário de classe recusa o login', '204', 'alta', 'em atendimento', '2026-12-01 09:40', NULL, 11, 6, '{"sistema": "Diário de classe", "versao": "2.8", "mensagem_erro": "Usuário bloqueado"}'),  -- 63
    ('Sem internet na sala 105 de novo', '105', 'alta', 'fechado', '2026-12-02 13:10', '2026-12-02 15:00', 2, 2, '{"ponto": "P-105-01", "sintoma": "sem internet", "maquinas_afetadas": 25, "switch": {"andar": 1, "porta": 12}}'),  -- 64
    ('Fone do laboratório sem microfone', 'Lab 3', 'baixa', 'em atendimento', '2026-12-03 10:30', NULL, 12, 5, '{"componente": "microfone do fone", "sintoma": "não capta voz", "testes": ["outra porta usb"]}'),  -- 65
    ('Atualizar o navegador da secretaria', 'Secretaria', 'baixa', 'em atendimento', '2026-12-04 15:20', NULL, 8, 7, NULL),  -- 66
    ('Diário de classe fora do ar', 'Coordenação', 'alta', 'fechado', '2026-12-07 07:40', '2026-12-07 08:50', 3, 7, '{"sistema": "Diário de classe", "versao": "2.8", "mensagem_erro": "Erro 500"}'),  -- 67
    ('Teclado com teclas presas', '204', 'média', 'aberto', '2026-12-07 10:00', NULL, 1, 5, NULL),  -- 68
    ('Projetor desligando sozinho', 'Lab 3', 'média', 'em atendimento', '2026-12-10 08:00', NULL, 2, 4, '{"componente": "filtro", "sintoma": "superaquece e desliga", "testes": ["tomada"]}'),  -- 69
    ('Impressora não imprime frente e verso', 'Biblioteca', 'baixa', 'aberto', '2026-12-10 14:30', NULL, 5, 3, NULL),  -- 70
    ('Notebook do carrinho sem carregar', 'Biblioteca', 'média', 'fechado', '2026-12-11 09:20', '2026-12-11 16:00', 10, 1, '{"componente": "carregador", "sintoma": "não carrega", "testes": ["outra tomada"], "garantia": true}'),  -- 71
    ('Sem acesso ao e-mail da escola', 'Coordenação', 'alta', 'fechado', '2026-12-14 07:55', '2026-12-14 09:30', 6, 6, '{"sistema": "E-mail da escola", "versao": "web", "mensagem_erro": "Senha incorreta"}'),  -- 72
    ('Rede lenta no laboratório', 'Lab 3', 'média', 'em atendimento', '2026-12-14 10:10', NULL, 7, 2, '{"ponto": "P-LAB3-01", "ip": "10.0.3.1", "sintoma": "lentidão", "maquinas_afetadas": 12, "switch": {"andar": 2, "porta": 1}}'),  -- 73
    ('Computador 7 com tela preta', '204', 'alta', 'aberto', '2026-12-15 08:30', NULL, 1, 1, NULL),  -- 74
    ('Leitor de código de barras falhando', 'Biblioteca', 'baixa', 'aberto', '2026-12-15 15:00', NULL, 5, 5, NULL),  -- 75
    ('Senha do Wi-Fi dos visitantes', 'Coordenação', 'baixa', 'fechado', '2026-12-16 09:00', '2026-12-16 09:40', 9, 2, NULL),  -- 76
    ('Imagem amarelada no projetor', '105', 'média', 'aberto', '2026-12-16 13:20', NULL, 3, NULL, NULL),  -- 77
    ('Impressora da secretaria offline', 'Secretaria', 'alta', 'em atendimento', '2026-12-17 08:05', NULL, 8, 3, '{"componente": "placa de rede", "sintoma": "offline", "testes": ["cabo de rede"], "garantia": true}'),  -- 78
    ('Instalar Python nos computadores', 'Lab 3', 'média', 'aberto', '2026-12-17 16:45', NULL, 7, NULL, NULL),  -- 79
    ('Computador 12 não liga de novo', '204', 'alta', 'aberto', '2026-12-18 07:35', NULL, 1, NULL, NULL);  -- 80

-- Quem atendeu cada chamado (N:N). Alguns chamados tiveram dois técnicos; os abertos, nenhum ainda.
INSERT INTO chamado_tecnico (numero_chamado, matricula_tecnico, data_atendimento) VALUES
    (1, 'T-011', '2026-09-01'),  (2, 'T-014', '2026-09-01'),  (3, 'T-020', '2026-09-02'),
    (4, 'T-023', '2026-09-03'),  (4, 'T-014', '2026-09-03'),  (5, 'T-020', '2026-09-04'),
    (6, 'T-011', '2026-09-08'),  (7, 'T-027', '2026-09-08'),  (8, 'T-014', '2026-09-09'),
    (9, 'T-023', '2026-09-10'),  (10, 'T-011', '2026-09-11'),  (11, 'T-031', '2026-09-14'),
    (12, 'T-011', '2026-09-15'),  (12, 'T-031', '2026-09-15'),  (13, 'T-027', '2026-09-16'),
    (14, 'T-023', '2026-09-17'),  (15, 'T-020', '2026-09-18'),  (16, 'T-027', '2026-09-21'),
    (17, 'T-014', '2026-09-22'),  (18, 'T-031', '2026-09-23'),  (19, 'T-027', '2026-09-24'),
    (19, 'T-023', '2026-09-24'),  (20, 'T-011', '2026-09-25'),  (21, 'T-020', '2026-09-28'),
    (22, 'T-020', '2026-09-29'),  (23, 'T-027', '2026-09-30'),  (24, 'T-014', '2026-10-01'),
    (25, 'T-031', '2026-10-05'),  (26, 'T-023', '2026-10-06'),  (27, 'T-020', '2026-10-07'),
    (28, 'T-027', '2026-10-08'),  (29, 'T-011', '2026-10-09'),  (30, 'T-014', '2026-10-13'),
    (31, 'T-027', '2026-10-14'),  (32, 'T-023', '2026-10-15'),  (33, 'T-011', '2026-10-16'),
    (34, 'T-031', '2026-10-19'),  (34, 'T-011', '2026-10-19'),  (35, 'T-027', '2026-10-20'),
    (36, 'T-020', '2026-10-21'),  (36, 'T-023', '2026-10-21'),  (37, 'T-023', '2026-10-22'),
    (38, 'T-014', '2026-10-23'),  (39, 'T-023', '2026-10-26'),  (39, 'T-031', '2026-10-26'),
    (40, 'T-011', '2026-10-27'),  (41, 'T-027', '2026-10-28'),  (42, 'T-031', '2026-10-29'),
    (43, 'T-027', '2026-10-30'),  (44, 'T-014', '2026-11-03'),  (44, 'T-039', '2026-11-03'),
    (45, 'T-020', '2026-11-04'),  (46, 'T-027', '2026-11-05'),  (47, 'T-039', '2026-11-06'),
    (48, 'T-023', '2026-11-09'),  (49, 'T-011', '2026-11-10'),  (50, 'T-031', '2026-11-11'),
    (51, 'T-027', '2026-11-12'),  (53, 'T-023', '2026-11-16'),  (54, 'T-020', '2026-11-17'),
    (55, 'T-014', '2026-11-18'),  (56, 'T-027', '2026-11-19'),  (56, 'T-039', '2026-11-19'),
    (57, 'T-011', '2026-11-23'),  (58, 'T-023', '2026-11-24'),  (59, 'T-039', '2026-11-25'),
    (60, 'T-020', '2026-11-26'),  (61, 'T-031', '2026-11-27'),  (62, 'T-014', '2026-11-30'),
    (63, 'T-027', '2026-12-01'),  (64, 'T-023', '2026-12-02'),  (64, 'T-039', '2026-12-02'),
    (65, 'T-011', '2026-12-03'),  (66, 'T-039', '2026-12-04'),  (67, 'T-027', '2026-12-07'),
    (67, 'T-031', '2026-12-07'),  (69, 'T-014', '2026-12-10'),  (71, 'T-031', '2026-12-11'),
    (72, 'T-027', '2026-12-14'),  (73, 'T-023', '2026-12-14'),  (76, 'T-023', '2026-12-16'),
    (78, 'T-020', '2026-12-17');

-- Equipamentos envolvidos em cada chamado (N:N).
INSERT INTO chamado_equipamento (numero_chamado, patrimonio_equipamento, observacao) VALUES
    (1, 'PAT-0212', 'Fonte trocada'),
    (2, 'PAT-0350', NULL),
    (4, 'PAT-0420', NULL),
    (5, 'PAT-0501', 'Rolo de tração limpo'),
    (9, 'PAT-0420', 'Firmware atualizado'),
    (11, 'PAT-0212', NULL),
    (12, 'PAT-0213', NULL),
    (17, 'PAT-0150', NULL),
    (18, 'PAT-0213', NULL),
    (21, 'PAT-0501', 'Toner W1105A trocado'),
    (36, 'PAT-0501', 'Placa de rede trocada na garantia'),
    (42, 'PAT-0703', NULL),
    (44, 'PAT-0350', 'Ventoinha limpa'),
    (45, 'PAT-0501', NULL),
    (50, 'PAT-0213', 'Pente de memória trocado'),
    (54, 'PAT-0510', NULL),
    (60, 'PAT-0510', 'Toner T544 trocado'),
    (61, 'PAT-0502', NULL),
    (62, 'PAT-0151', NULL),
    (64, 'PAT-0420', NULL),
    (69, 'PAT-0350', NULL),
    (70, 'PAT-0510', NULL),
    (71, 'PAT-0702', 'Carregador trocado'),
    (77, 'PAT-0150', NULL),
    (78, 'PAT-0501', NULL),
    (80, 'PAT-0212', NULL);

-- O que os técnicos anotaram (entidade fraca: a sequência recomeça em cada chamado).
INSERT INTO andamento (numero_chamado, sequencia, data_hora, texto) VALUES
    (1, 1, '2026-09-01 09:00', 'Fonte queimada; trocada pela reserva'),
    (1, 2, '2026-09-01 11:40', 'Computador ligou; chamado fechado'),
    (2, 1, '2026-09-01 10:00', 'Cabo HDMI testado; problema no projetor'),
    (2, 2, '2026-09-01 10:50', 'Projetor reiniciado; imagem voltou'),
    (4, 1, '2026-09-03 13:30', 'Switch da sala 105 sem energia'),
    (4, 2, '2026-09-03 14:20', 'Fonte do switch trocada; internet voltou'),
    (9, 1, '2026-09-10 09:00', 'Roteador reiniciando sozinho; firmware desatualizado'),
    (9, 2, '2026-09-10 12:30', 'Firmware atualizado; Wi-Fi estável'),
    (12, 1, '2026-09-15 13:20', 'Disjuntor do laboratório desarmado'),
    (12, 2, '2026-09-15 14:10', 'Disjuntor religado; todos os computadores ligaram'),
    (15, 1, '2026-09-18 09:00', 'Driver da webcam não encontrado; pedido ao fornecedor'),
    (19, 1, '2026-09-24 08:00', 'Servidor do sistema de notas travado'),
    (19, 2, '2026-09-24 08:50', 'Serviço reiniciado; sistema no ar'),
    (36, 1, '2026-10-21 14:00', 'Placa de rede com defeito; impressora na garantia'),
    (39, 1, '2026-10-26 08:20', 'Switch do laboratório travado'),
    (39, 2, '2026-10-26 10:20', 'Switch reiniciado e porta 1 trocada; rede voltou'),
    (47, 1, '2026-11-06 09:00', 'Bateria do nobreak no fim da vida útil; pedida ao fornecedor'),
    (55, 1, '2026-11-19 10:00', 'Lente riscada; orçamento pedido'),
    (56, 1, '2026-11-19 09:50', 'Servidor da biblioteca sem espaço em disco'),
    (56, 2, '2026-11-19 11:00', 'Arquivos antigos movidos; sistema no ar'),
    (63, 1, '2026-12-01 10:30', 'Conta bloqueada por tentativas erradas; aguardando a secretaria'),
    (64, 1, '2026-12-02 13:30', 'Mesmo switch do chamado 4, porta 12'),
    (64, 2, '2026-12-02 15:00', 'Cabo da porta 12 refeito; internet voltou'),
    (67, 1, '2026-12-07 08:00', 'Servidor do diário de classe travado'),
    (67, 2, '2026-12-07 08:50', 'Serviço reiniciado; diário no ar'),
    (69, 1, '2026-12-10 08:30', 'Projetor superaquecendo; filtro sujo'),
    (73, 1, '2026-12-14 10:40', 'Teste de velocidade: 3 Mbps; o contratado é 100 Mbps'),
    (78, 1, '2026-12-17 08:30', 'Impressora sem IP; cabo de rede conferido');

COMMIT;
