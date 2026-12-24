# Triagem de chamados 1.0

Programa de terminal para o help desk da escola. Registra chamados de suporte,
classifica a prioridade, organiza a fila por ordem de chegada e gera relatórios.

## O que ele faz

- Abre chamados com descrição e sala, e classifica a prioridade (alta, média ou baixa) com o prazo de atendimento
- Atende por ordem de chegada e permite desfazer o último atendimento
- Busca um chamado pelo número e mostra a fila ordenada por prazo
- Mostra o resumo por prioridade e exporta a fila para `chamados.json`
- Guarda a fila em `chamados.csv`, que continua lá quando o programa fecha
- Ferramenta extra: `pastas.py` mede o tamanho de uma pasta e das subpastas

## Como instalar

Precisa do Python 3.12 ou mais novo.

```bash
git clone https://github.com/SEU-USUARIO/triagem-chamados.git
cd triagem-chamados
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Como usar

```bash
python chamados.py
```

## Como testar

```bash
pytest
```

## Limitações conhecidas

- O histórico do desfazer some quando o programa fecha.
- Dois técnicos não podem usar a mesma fila ao mesmo tempo.
- Depois de atender o chamado de maior número, um número pode ser reaproveitado.

Essas três ficam para a versão 2.0, com banco de dados.

## Autoria

Feito por NOME DO ESTUDANTE, 2º ano do Técnico em Desenvolvimento de Sistemas.
