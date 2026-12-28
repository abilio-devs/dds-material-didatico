# Dicionário de dados da estação (capítulo BD11)

Dados **inventados** pelo `gerar_leituras.py` (semente fixa: sempre os mesmos), seguindo as regras
da Estação 1.0 do capítulo EL10. Nenhum dado de pessoa: a estação mede a sala, não quem está nela.

## leituras.csv (dado bruto, como o `gravar_leituras.py` do EL10 grava)

| Coluna | Tipo | Unidade e faixa | De onde vem |
|---|---|---|---|
| `sessao` | texto | `AAAA-MM-DD-sala` (ex.: `2026-12-08-lab2`) | o nome dado por quem ligou a estação |
| `t_s` | inteiro | segundos desde que a placa ligou (0, 5, 10…) | `millis() / 1000` do ESP32 |
| `temp_c` | decimal (1 casa) | °C, de -40 a 80 | DHT22 |
| `umid_pct` | decimal (1 casa) | % de umidade relativa, de 0 a 100 | DHT22 |
| `luz_pct` | inteiro | % da escala do conversor A/D (0 a 100), **não é lux** | LDR no GPIO 34 |
| `ventilador` | 0 ou 1 | 1 = ligado | histerese: liga em 28 °C, desliga em 26 °C |
| `alerta` | 0 ou 1 | 1 = alerta | 28 °C ou mais, ou umidade acima de 70 % |

Uma leitura a cada 5 s. Quando o DHT22 falha, a leitura não existe (lacuna de 10 s).
Seis sessões de 1 hora (714 leituras cada: 6 falhas por sessão).

## sessoes.csv (preenchido por quem liga a estação: uma linha por sessão)

| Coluna | Exemplo | Para quê |
|---|---|---|
| `sessao` | `2026-12-08-lab2` | o mesmo código do leituras.csv |
| `inicio` | `2026-12-08 13:10:00` | a hora em que a placa ligou (o `t_s = 0`) |
| `local` | `Lab 2` | a sala |

A placa reiniciou? É uma sessão nova (o `t_s` volta a 0).

## Outros arquivos

- `monitor_2026-12-18-lab2.txt`: o texto do Monitor Serial da sessão de 18/12 (meia hora), uma linha JSON por leitura, com mensagens no meio.
- `leituras_com_erro.csv`: 14 linhas com problemas de propósito (Passo 2). Rode só com `--testar`.
- `leituras_tratadas.csv`: o dado tratado (com `data_hora`), gerado por `etl_leituras.py --tratado`.
- `leituras.json` e `leituras_minuto.json`: as coleções do MongoDB prontas (JSON estendido), para importar pelo Compass se o ETL não rodar.
