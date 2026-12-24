# Help desk do laboratório: o banco de dados

Banco de dados do help desk da escola, do modelo à busca por chamados parecidos.
PostgreSQL 16 no Neon (com pgvector), MongoDB Atlas para os documentos e Python 3.12+.
Projeto final da Parte III (Banco de Dados) do 2º ano do Técnico em Desenvolvimento de Sistemas.

## O que ele faz

- Guarda os chamados, os usuários, os técnicos, os equipamentos e o histórico de cada chamado (10 tabelas na 3FN)
- Recusa dado errado: status fora da lista, prazo negativo, e-mail repetido, fechamento antes da abertura
- Responde aos relatórios da coordenação (por técnico, por status, por mês, tempo médio) e às views da fila
- Dá a cada pessoa só o que o trabalho dela exige (perfis atendente, técnico e gestor) e esconde o contato pessoal (LGPD)
- Grava sozinho a data de fechamento e a auditoria de quem mudou cada chamado (triggers)
- Guarda os chamados também como documentos no MongoDB, e as leituras da estação do laboratório (4641) num esquema próprio
- Acha os chamados parecidos com um chamado novo (pgvector)

## Diagrama

![Diagrama ER do help desk](docs/diagrama_er.png)

O modelo lógico está em `logico.json` (conferido pelo `conferir_logico.py`, BD3).

## Como instalar

```bash
git clone https://github.com/SEU-USUARIO/helpdesk-bd.git
cd helpdesk-bd
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

Copie o `.env.exemplo` para `.env` e cole a sua string de conexão do Neon e do Atlas.
O `.env` nunca vai para o Git.

## Como subir o banco

No DBeaver, conectado no seu Neon como `neondb_owner`, rode os scripts **nesta ordem** (Alt+X em cada um):

| Ordem | Script | O que faz | Capítulo |
|---|---|---|---|
| 1 | `sql/04_criar_tabelas.sql` | as 10 tabelas | BD4 |
| 2 | `sql/05_restricoes.sql` | CHECK, UNIQUE, ON DELETE e o JSONB `detalhes_tecnicos` | BD5 |
| 3 | `sql/06_popular.sql` | os 80 chamados de exemplo | BD6 |
| 4 | `sql/07_relatorios.sql` | os relatórios (só consultas) | BD7 |
| 5 | `sql/08_views.sql` | as views | BD8 |
| 6 | `sql/08_permissoes.sql` | os perfis e as pessoas (senha **fora** do script) | BD8 |
| 7 | `sql/09_funcoes.sql`, `09_procedures.sql`, `09_triggers.sql`, `09_auditoria.sql` | PL/pgSQL | BD9 |
| 8 | `sql/11_criar_estacao.sql`, `11_popular_estacao.sql` | as leituras da estação, no esquema `estacao` (antes: `CREATE SCHEMA IF NOT EXISTS estacao; SET search_path TO estacao;`) | BD11 |
| 9 | `sql/12_vetores.sql`, `12_popular_vetores.sql` | pgvector e os vetores dos chamados | BD12 |

Para recomeçar do zero: `sql/00_apagar_tudo.sql` (apaga tudo; faça antes um branch no Neon).
Os documentos do MongoDB vêm do `python etl_chamados.py` (BD10) e do `python etl_leituras.py --destino mongo` (BD11).

## Como usar

```bash
python chamados_bd.py                 # o programa de chamados 2.0 (BD7)
python parecidos.py 44                # os 5 chamados mais parecidos com o 44
python parecidos.py --texto "Projetor da 105 desligando sozinho"
```

## Como testar

```bash
pytest
python conferir_projeto.py --do-zero  # sobe tudo do zero numa transação desfeita e confere
```

## Limitações conhecidas

- Os vetores vêm de um método simples (TF-IDF + SVD) treinado só com as 80 descrições: palavra que não aparece nelas (por exemplo, "datashow") não conta.
- Os dados são inventados. Com dados reais, a auditoria LGPD do BD8 precisa ser refeita.
- (escreva as suas)

## Autoria

Feito por NOME DO ESTUDANTE, 2º ano do Técnico em Desenvolvimento de Sistemas.
