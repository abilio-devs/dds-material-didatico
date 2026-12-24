"""Lista de prática do BD11, exercício 15: qual banco para cada caso?

Para cada caso, troque o None por UM destes tipos (escreva igual, em minúscula):
  "relacional", "documento", "chave-valor", "grafo", "colunar", "series temporais"
e escreva o motivo, em uma frase, no README (o motivo vale mais que o nome do banco).
Rode:  pytest lista
"""
CASOS = {
    # Os cinco da fábrica (slides da professora)
    1: None,   # Folha de pagamento dos funcionários
    2: None,   # Catálogo com milhares de peças diferentes, cada tipo com os seus campos
    3: None,   # Saber quem está logado no app, em milissegundos
    4: None,   # Rede de fornecedores: quem fornece para quem, e para quem esse fornece
    5: None,   # Bilhões de leituras de sensores para somar por mês
    # O help desk
    6: None,   # Chamados, técnicos, prazos e quem atendeu o quê (o banco do BD4 ao BD9)
    7: None,   # O resumo da tela inicial, que 40 técnicos abrem toda hora: guardar pronto por 5 min
    8: None,   # Que equipamentos dependem do roteador da sala 105, e quais dependem desses
    # A estação
    9: None,   # 50 estações, uma leitura a cada 5 s: média por hora, e apagar o que tem mais de 1 ano
    10: None,  # O contador "leituras recebidas hoje" de cada estação, somando 1 a cada leitura
    11: None,  # O registro de cada sessão: placa, versão do programa e campos extras que mudam
    12: None,  # Os empréstimos de notebooks: aluno, notebook, devolução e multa por atraso
}
