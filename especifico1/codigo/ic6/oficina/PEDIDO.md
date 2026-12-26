# O haras da dona Célia

A dona Célia cria cavalos e recebe hóspedes no fim de semana. Um técnico pôs tudo na mesma rede, com a senha no quadro da recepção. Na última temporada, um hóspede abriu uma porteira pelo celular, sem querer.

O que precisa existir, no bloco `192.168.40.0/23`:

| Rede | Aparelhos |
| --- | --- |
| hospedes | 100 |
| cameras | 30 |
| porteiras | 12 |
| escritorio | 10 |

Portas usadas: câmeras, 554; página das porteiras, 80; programa do escritório que recebe os avisos, 8080; internet, 443.

Preencha o `plano.csv` e o `regras.csv` desta pasta. O roteador fica no **primeiro** endereço de cada rede. Toda regra tem um motivo escrito. Confira com:

    python conferir_rede.py oficina

O `casos.csv` é o combinado com ela: não mude. Tudo é inventado para a aula.
