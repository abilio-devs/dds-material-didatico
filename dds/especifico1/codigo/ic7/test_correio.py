from correio import Correio


def com(*nomes):
    correio = Correio()
    for nome in nomes:
        correio.conectar(nome)
    return correio


def test_quem_assinou_recebe():
    c = com("painel", "tecnico")
    c.assinar("painel", "escola/+/leitura")
    c.publicar("escola/lab2/leitura", "29.2")
    assert c.caixas == {"painel": [("escola/lab2/leitura", "29.2")], "tecnico": []}


def test_quem_chega_tarde_perde_a_comum():
    c = com("painel")
    c.publicar("escola/lab2/leitura", "29.2")
    c.assinar("painel", "#")
    assert c.caixas["painel"] == []


def test_quem_chega_tarde_recebe_a_guardada():
    c = com("painel")
    c.publicar("escola/lab2/estado", "online", guardar=True)
    c.publicar("escola/lab2/estado", "offline", guardar=True)
    c.assinar("painel", "escola/+/estado")
    assert c.caixas["painel"] == [("escola/lab2/estado", "offline")]


def test_guardar_vazio_apaga():
    c = com("painel")
    c.publicar("escola/lab2/estado", "online", guardar=True)
    c.publicar("escola/lab2/estado", "", guardar=True)
    c.assinar("painel", "#")
    assert c.caixas["painel"] == []


def test_dois_filtros_uma_entrega():
    c = com("painel")
    c.assinar("painel", "escola/#")
    c.assinar("painel", "escola/+/leitura")
    c.publicar("escola/lab2/leitura", "29.2")
    assert len(c.caixas["painel"]) == 1


def test_testamento():
    c = com("painel")
    c.assinar("painel", "#")
    c.conectar("estacao", ("escola/lab2/estado", "offline", True))
    c.cair("estacao")
    assert c.caixas["painel"] == [("escola/lab2/estado", "offline")]
