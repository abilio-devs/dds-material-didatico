# A horta comunitária

O posto de saúde do bairro tem uma horta com 20 canteiros. Quem quer cuidar de um faz a reserva num aplicativo. A Dona Neusa coordena, e quem fez o aplicativo mudou de cidade. Sobrou a API, o `horta.py`: `python horta.py` liga em `http://localhost:8093`.

**As regras**

1. Os canteiros vão de 1 a 20. Fora disso, a resposta é 404.
2. `reservar` recebe `{"nome": "..."}`, com 2 a 30 letras. Só vale em canteiro livre. A resposta é 201.
3. Cada pessoa cuida de até **2** canteiros.
4. `regar` soma uma rega e só vale em canteiro ocupado.
5. `devolver` deixa o canteiro livre. Quem reservar depois começa com **zero** regas.
6. Dado errado é 400. Ação fora de hora é 409, e **nada muda** no canteiro.

**Os pedidos**

| Pedido | Devolve |
| --- | --- |
| `GET /api/canteiros/3` | `{"numero": 3, "livre": true, "dono": null, "regas": 0}` |
| `POST /api/canteiros/3/reservar` | O canteiro, depois da ação |
| `POST /api/canteiros/3/regar` | O canteiro, depois da ação |
| `POST /api/canteiros/3/devolver` | O canteiro, depois da ação |
| `POST /api/zerar` | Tudo volta ao começo. Só existe para testar |

Recado da Dona Neusa: “A Josefa pegou um canteiro ontem, e já aparecia com quinze regas. E eu queria ter certeza de que nada estraga quando vocês mudarem alguma coisa.”
