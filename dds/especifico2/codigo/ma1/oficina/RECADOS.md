# Recados: a internet da serra

Uma cooperativa de moradores leva internet a 340 casas, em três ruas altas: **Mirante**, **Ladeira** e **Cruzeiro**. Quem atende é a Neide, sozinha, das 18h às 21h. Ela pediu ajuda depois de uma noite difícil.

**Neide:** “Naquela terça, chegaram 14 mensagens em quarenta minutos. Respondi uma por uma, na ordem. Quando cheguei na última, eu tinha perdido a mais importante.”

**Beto, que sobe no poste:** “Eu só preciso saber a rua e se é uma casa ou várias. Se são várias, é a caixa do poste. Ela me ligou para trocar pilha de controle remoto.”

**A regra da cooperativa:** a Neide resolve o que dá para resolver por mensagem. O Beto vai à rua. A empresa que vende o sinal só é chamada se as três ruas caírem. Pagamento e cadastro são com a Neide.

## O que entregar

As mensagens estão no `mensagens.csv`. Crie o `triagem.csv`, separado por ponto e vírgula, com uma linha para cada uma:

| Coluna | O que escrever |
|---|---|
| `numero` | O número da mensagem |
| `tipo` | `incidente`, `pedido`, `duvida`, `melhoria` ou `golpe` |
| `prioridade` | `alta`, `media` ou `baixa` |
| `nivel` | `1` para a Neide, `2` para o Beto, `3` para a empresa do sinal |
| `junto_com` | Se é o mesmo incidente de outra mensagem, o número da **primeira**. Senão, vazio |

Depois, rode `python provas.py`, dentro desta pasta.
