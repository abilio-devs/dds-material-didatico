# O clube de dominó

O clube guarda as fichas dos sócios num programa de 1998, que só sabe exportar o `socios.csv`. O programa novo já está pronto e usa o banco `clube.db`. Falta mudar as fichas. Quem comanda é o seu `mudar.py`.

**Seu Valdemar (presidente):** “São quinze linhas. Se chegarem catorze, eu vou perguntar qual foi.”

**Dona Eunice (tesoureira):** “A mensalidade é o que me importa. Quem é isento paga zero, mas é sócio igual aos outros.”

**Programador do sistema novo:** “Nome na ordem normal, com maiúsculas só no começo. Data como 1998-03-12. Dinheiro em centavos, sem vírgula. Na dúvida, não invente: mande para a lista de pendências, com o motivo.”

O que o `mudar.py` precisa fazer:

- ler o `socios.csv` e gravar no `clube.db`, com a tabela que está no `nova.sql`;
- escrever o `pendencias.csv`, com as colunas `ficha` e `motivo`, separadas por ponto e vírgula;
- poder rodar duas vezes sem estragar nada.

Confira com `python provas.py`. Os nomes e os telefones são inventados.
