# O clube de balões do seu Anselmo

O clube tem dois campos de decolagem, o `norte` e o `sul`. Cada campo tem um poste com uma placa que mede o vento. Hoje, um rapaz telefona para cada piloto. No último domingo, ele esqueceu um.

Cada poste publica:

| Tópico | O que leva | De quanto em quanto |
| --- | --- | --- |
| `balonismo/CAMPO/vento` | A velocidade, em km/h | 10 segundos |
| `balonismo/CAMPO/rajada` | Uma rajada acima de 25 km/h | Quando acontece |
| `balonismo/CAMPO/bateria` | A carga, em % | 1 hora |
| `balonismo/CAMPO/estado` | `online` ou `offline` | Quando muda |

O seu Anselmo publica em `balonismo/aviso`: “voo liberado” ou “hoje não”. A pousada ao lado usa o mesmo broker.

1. Preencha o `filtros.csv`, com o motivo de cada linha, e confira:

       python conferir_topicos.py oficina

2. Faça o `decisoes.md`: para cada tópico, se a mensagem fica **guardada**, qual o **QoS** e por quê.

O `casos.csv` é o combinado com ele: não mude. Tudo é inventado para a aula.
