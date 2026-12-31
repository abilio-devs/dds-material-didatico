# O bazar da paróquia

Uma vez por mês, a paróquia vende roupas e objetos usados. A lista das peças e as reservas passaram para uma página, feita por um sobrinho com boa vontade. `node bazar.mjs` liga em `http://127.0.0.1:8096`.

**As regras**

1. A lista das 60 peças abre para qualquer pessoa. No sábado, às 8h, umas **300** entram quase juntas. A lista precisa chegar em até **1 segundo** para 95% delas.
2. Para reservar, a pessoa escreve o nome e o telefone. O preço é **o da lista**.
3. Quem visita vê que uma peça foi reservada e o nome de quem reservou. O **telefone** só interessa à organização.
4. Qualquer pessoa pode deixar um recado, que aparece como foi escrito.
5. O cartaz com o horário e os preços precisam servir a quem enxerga pouco e a quem usa leitor de tela.

**Os pedidos:** `GET /api/pecas`, `GET /api/reservas`, `POST /api/reservas` com `{"nome", "telefone", "peca"}`, `GET /api/recados` e `POST /api/recados` com `{"texto"}`.

Recado da Irmã Celina: “No mês passado, alguém levou um casaco por um real e jurou que era o preço da página. E uma senhora recebeu ligação de um estranho que sabia o que ela tinha reservado. Posso abrir no sábado?”
