# Recados: o Teatro Municipal de Pedra Rasa

O teatro tem 180 lugares e vende ingresso num programa de 2009. O novo já está pronto e testado, e o treinamento foi dado. Falta trocar.

**Dalva, da bilheteria:** “Vendo no balcão, das 10h às 22h, de terça a domingo. Na segunda, o prédio fica trancado, e ninguém tem a chave. Sexta, sábado e domingo tem peça às 20h. Se eu ficar sem sistema com fila na porta, eu choro.”

**Seu Abel, da técnica:** “Eu cuido do computador velho e da cópia. Posso qualquer dia, até as 14h. Depois, monto o palco.”

**Tainá, do programa novo:** “A troca leva umas duas horas e pouco. Se der errado, a volta leva 25 minutos: eu medi. Preciso de três horas de folga.”

**A diretora, Irene:** “Quem decide sou eu. Só não me liguem para perguntar se está tudo bem. Digam o que falta e até que horas eu posso responder.”

**Um bilhete no monitor:** “QUARTA 13h: o programa travou, não anotou nada. Fila até a rua!!!”

## Os arquivos

- `movimento.csv`: ingressos vendidos por dia e hora, na média das últimas oito semanas.
- `roteiro.json`: o plano que a equipe anterior deixou. Alguém desconfia dele.
- `provas.py`: confere o seu trabalho. Rode com `python provas.py`, dentro desta pasta.

## O que o `provas.py` espera no seu `janela.py`

- `ler(caminho)` devolve `{("terça", 10): 6, …}`.
- `sem_medida(movimento)` devolve a lista de `(dia, hora)` que falta, entre 10 e 21, nos dias que aparecem no arquivo.
- `melhor(movimento, horas)` devolve `(dia, primeira_hora, ingressos)` da janela de horas seguidas, no mesmo dia, com menos vendas. Janela com hora sem medida não vale.
