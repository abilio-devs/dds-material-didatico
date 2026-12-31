# Requisitos do Help Desk, versão 1.1

## O que o sistema faz

- **RF01.** Qualquer pessoa abre um chamado, com a sala (até 40 letras) e o problema (de 5 a 300 letras), e recebe um número.
- **RF02.** O sistema calcula a prioridade e o prazo. Sala inteira parada ou sala grande: alta, 2 horas. Alguém impedido de trabalhar: média, 24 horas. O resto: baixa, 120 horas.
- **RF03.** Um técnico assume um chamado aberto, e o nome dele aparece.
- **RF04.** O técnico marca como resolvido, e o sistema avisa quem abriu.
- **RF05.** O chamado resolvido, sem resposta, fecha sozinho depois de 48 horas.
- **RF06.** Quem abriu pode reabrir em até 120 horas.
- **RF07.** A coordenação é avisada quando um chamado de prioridade alta atrasa.
- **RF08.** Cada pessoa vê só o que o seu perfil permite.
- **RF09.** Pedido repetido para o mesmo equipamento é juntado ao primeiro.
- **RF10.** A coordenação tira um relatório do mês.

## Como ele se comporta

- **RNF01.** A fila aparece em até 2 segundos, em 95% das vezes, com 100 chamados.
- **RNF02.** As telas são rápidas e fáceis de usar.
- **RNF03.** Tudo funciona só com o teclado.
- **RNF04.** Tudo funciona numa tela de 360 pontos de largura.
