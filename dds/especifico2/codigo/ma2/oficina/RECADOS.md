# Recados: o Planetário Municipal

Um planetário pequeno, com 60 lugares, vive de um projetor, um computador e um programa que controla sessões e ingressos. Quem cuida de tudo é o Otávio, que tem **14 horas** neste mês.

**Otávio:** “Eu passo o mês apagando incêndio. No fim, ninguém vê o que eu fiz, e o projetor continua sujo.”

**A diretora, Rosa:** “Eu quero o céu em três dimensões! Vi num vídeo. Mas também quero que a sessão das 15h pare de apagar no meio.”

**O contador:** “Desde o dia 1º, a prefeitura exige a classificação indicativa em todo ingresso. Sem isso, é multa.”

**Um bilhete no projetor:** “Limpar o filtro a cada 3 meses. Última vez: 7 meses atrás.”

## O que entregar

As demandas estão no `demandas.csv`, com as horas que o Otávio calculou. Crie o `plano.csv`, separado por ponto e vírgula, com uma linha para cada uma:

| Coluna | O que escrever |
|---|---|
| `numero` | O número da demanda |
| `tipo` | `corretiva`, `adaptativa`, `perfectiva` ou `preventiva` |
| `quando` | `mes` (entra nas 14 horas), `depois` ou `nao` |
| `motivo` | Uma frase curta, para a Rosa entender |

Depois, rode `python provas.py`, dentro desta pasta.
