"""Lista de prática do BD8, exercício 14: preparar dados de chamados sem expor pessoas.

Complete as três funções (troque o `raise NotImplementedError` pelo seu código) e rode:
    pytest lista
Nenhuma delas fala com o banco: é Python puro (texto, listas e dicionários, como no LP10).
"""


def mascarar_email(email):
    """Esconde o e-mail, deixando a primeira letra e o domínio: 'caio.nunes@example.com'
    vira 'c***@example.com'. Sempre três asteriscos, qualquer que seja o tamanho do nome.
    Um texto sem @ não é e-mail: levante ValueError.
    """
    raise NotImplementedError


def mascarar_telefone(telefone):
    """Troca por * todos os dígitos, menos os 4 últimos; o resto (parênteses, espaço, traço)
    fica igual: '(11) 98765-0002' vira '(**) *****-0002'.
    """
    raise NotImplementedError


def pseudonimizar(chamados):
    """Prepara chamados para sair do banco (para uma análise, por exemplo) sem dado pessoal direto.

    Recebe uma lista de dicionários com as chaves numero, descricao, sala, id_usuario, nome e
    email. Devolve uma tupla (lista_nova, tabela):
    - lista_nova: dicionários com numero, descricao, sala e usuario, em que usuario é um
      pseudônimo 'U01', 'U02', ... na ordem em que cada id_usuario aparece pela primeira vez
      (o mesmo usuário recebe sempre o mesmo pseudônimo); nome e email não vão;
    - tabela: o dicionário {pseudônimo: id_usuario}, que fica guardado SÓ com quem pode
      desfazer a troca.
    A lista recebida não pode mudar.
    """
    raise NotImplementedError
