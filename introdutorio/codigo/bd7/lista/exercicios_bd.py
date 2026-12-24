"""Lista de prática do BD7, exercícios 15 e 16: complete as funções.

Regras (as do Passo 6 e do Passo 7):
- todo valor que vem de fora vai por %s, sem aspas, numa tupla: (valor,)
- NUNCA f-string para montar o comando
- as funções recebem a conexão e NÃO fazem commit

Confira: pytest lista   (na pasta do projeto, com o .env configurado)
"""


def buscar_por_sala(conexao, sala):
    """Exercício 15a. Os chamados da sala, por número.

    Devolve uma lista de tuplas (numero, descricao, status). Sala sem chamado: lista vazia.
    """
    raise NotImplementedError("exercício 15a: complete esta função")


def resumo_por_status(conexao):
    """Exercício 15b. Quantos chamados há em cada status, como o resumo_por_prioridade do LP14.

    Devolve um dicionário {status: total} com os TRÊS status, mesmo os que tiverem zero:
    {"aberto": 8, "em atendimento": 9, "fechado": 63} no banco do livro.
    Dica: comece o dicionário com os três em zero e preencha com o resultado de um GROUP BY.
    """
    raise NotImplementedError("exercício 15b: complete esta função")


def fechar_chamado(conexao, numero, quando):
    """Exercício 16. Fecha o chamado: status 'fechado' e data_fechamento = quando.

    Só fecha se o chamado existir e ainda não estiver fechado.
    Devolve True se fechou e False se não mudou nada (número que não existe ou já fechado).
    Dica: o cursor que o execute devolve tem o atributo rowcount (o "UPDATE 1" do BD6).
    """
    raise NotImplementedError("exercício 16: complete esta função")
