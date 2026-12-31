# Auditoria da versão

Uma linha só está pronta quando tem **prova**: um comando, um print, um endereço ou o nome do teste.
Resultado: `ok`, `defeito` (com o número da Issue) ou `aceito` (com o motivo e quem decidiu).

| Lente | O que conferir | Resultado | Prova | Quem |
| --- | --- | --- | --- | --- |
| Segurança | Cada papel recebe 403 no que não é dele, até digitando o endereço | | | |
| Segurança | Nenhum segredo nos arquivos **nem no histórico** do Git | | | |
| Segurança | No ar, a documentação da API não abre, e o cookie tem `Secure` e `HttpOnly` | | | |
| Dados pessoais | A tela “Seus dados” diz tudo o que o banco guarda. Compare com as migrações | | | |
| Dados pessoais | O que entrou nesta versão tem finalidade, prazo e quem vê | | | |
| Acessibilidade | Dá para abrir e resolver um chamado **só com o teclado**, vendo onde está o foco | | | |
| Acessibilidade | Com a página em 200%, nada some nem se sobrepõe | | | |
| Acessibilidade | Toda informação dada por cor também está escrita | | | |
| Contrato | O `comparar_contrato.py` não acusa quebra, ou a quebra foi combinada | | | |
| Contrato | A versão instalada no celular ontem ainda funciona hoje | | | |
| Dia ruim | Sem internet, o texto não se perde, e a tela diz o que houve | | | |
| Dia ruim | A equipe sabe voltar a versão, e há quem faça isso hoje | | | |
