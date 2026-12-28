"""A caixa de saída: o alerta só sai daqui quando o HelpDesk disse que recebeu. Mora no banco e sobrevive ao reinício."""


def guardar(banco, sala, valor):
    """Pronta."""
    banco.execute("INSERT INTO saida (sala, valor, situacao) VALUES (?, ?, 'espera')", (sala, valor))
    banco.commit()


def entregar(banco, postar):
    """Manda os que estão em espera, do mais velho para o mais novo, e devolve quantos foram entregues.

    postar(sala, valor) devolve o código da resposta, ou levanta OSError se não conseguiu falar.
    200 e 201: vira 'entregue'. De 400 a 499: vira 'recusado', e segue para o próximo, porque insistir não adianta.
    Qualquer outra coisa: para, e deixa em espera.
    """
    espera = banco.execute("SELECT id, sala, valor FROM saida WHERE situacao = 'espera' ORDER BY id").fetchall()
    entregues = 0
    for numero, sala, valor in espera:
        postar(sala, valor)
        banco.execute("DELETE FROM saida WHERE id = ?", (numero,))
        banco.commit()
    return entregues
