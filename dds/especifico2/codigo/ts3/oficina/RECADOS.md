# O armário de encomendas

Um condomínio comprou um armário com portas numeradas. O porteiro guarda a encomenda, e o morador abre com um código. Quem cuida é a Rosa. O fabricante mandou um simulador, o `armario.py`, para a gente testar antes de instalar.

**As regras**

1. A porta fica **LIVRE**, **OCUPADA** ou **BLOQUEADA**.
2. `guardar` só vale em porta livre. O apartamento vai de 101 a 804, e o código tem 4 algarismos.
3. `abrir` com o código certo entrega a encomenda, e a porta fica livre.
4. Na **3ª** senha errada, a porta fica bloqueada. Só `desbloquear`, da Rosa, volta para ocupada, e a contagem recomeça do zero.
5. Depois de **48 horas**, há uma taxa de R$ 5. Com exatamente 48, ainda não. Morador com mais de 60 anos não paga nunca.

Recado da Rosa: “Morro de medo de a porta abrir para a pessoa errada. E de alguém ficar sem a encomenda porque o vizinho errou a senha dele.”
