from caderneta import anotar, sincronizar

A, B, C = ({"codigo": codigo, "texto": f"ponte {codigo}"} for codigo in "abc")


class Servidor:
    """Um servidor de mentira, que recusa alguns códigos por falta de rede."""

    def __init__(self, sem_rede_em=()):
        self.recebidas = []
        self.sem_rede_em = sem_rede_em

    def __call__(self, anotacao):
        if anotacao["codigo"] in self.sem_rede_em:
            raise ConnectionError
        self.recebidas.append(anotacao)


def test_com_rede_vai_tudo():
    servidor = Servidor()
    assert sincronizar([A, B, C], servidor) == []
    assert servidor.recebidas == [A, B, C]


def test_a_que_falhou_continua_na_caderneta():
    assert sincronizar([A], Servidor(sem_rede_em="a")) == [A]


def test_uma_falha_nao_segura_as_outras():
    servidor = Servidor(sem_rede_em="b")
    assert sincronizar([A, B, C], servidor) == [B]
    assert servidor.recebidas == [A, C]


def test_o_mesmo_codigo_nao_entra_duas_vezes():
    assert anotar([A], "ponte a", "a") == [A]


def test_anotar_guarda_no_fim():
    assert [uma["codigo"] for uma in anotar([A], "placa caída", "z")] == ["a", "z"]
