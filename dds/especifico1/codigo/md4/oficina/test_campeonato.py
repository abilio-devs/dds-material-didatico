"""Confere a Oficina do futsal. Crie as classes em campeonato.py, nesta pasta."""
import pytest

futsal = pytest.importorskip("campeonato", reason="crie o arquivo campeonato.py")


@pytest.fixture
def jogo():
    """Uma partida marcada, com um jogador em cada time."""
    azul, verde = futsal.Time("Azul"), futsal.Time("Verde")
    ana, bia = azul.inscrever("Ana", 10), verde.inscrever("Bia", 10)
    return futsal.Partida(azul, verde), ana, bia


@pytest.fixture
def torneio():
    """Um campeonato com uma partida marcada e uma jogadora no time da casa."""
    camp = futsal.Campeonato()
    azul = futsal.Time("Azul")
    ana = azul.inscrever("Ana", 10)
    return camp, camp.marcar(azul, futsal.Time("Verde")), ana


def test_etapa2_inscrever():
    time = futsal.Time("Azul")
    jogador = time.inscrever("Ana", 10)
    assert (jogador.nome, jogador.camisa) == ("Ana", 10)
    assert time.jogadores == [jogador]


def test_etapa2_camisa_repetida():
    time = futsal.Time("Azul")
    time.inscrever("Ana", 10)
    with pytest.raises(ValueError):
        time.inscrever("Bia", 10)
    assert len(time.jogadores) == 1


def test_etapa2_limite_de_12():
    time = futsal.Time("Azul")
    for camisa in range(1, 13):
        time.inscrever(f"Jogador {camisa}", camisa)
    with pytest.raises(ValueError):
        time.inscrever("Mais um", 13)
    assert len(time.jogadores) == 12


def test_etapa2_cada_time_tem_a_sua_lista():
    um, outro = futsal.Time("Azul"), futsal.Time("Verde")
    um.inscrever("Ana", 10)
    assert outro.jogadores == []


def test_etapa3_times_diferentes():
    time = futsal.Time("Azul")
    with pytest.raises(ValueError):
        futsal.Partida(time, time)


def test_etapa3_situacoes_em_ordem(jogo):
    partida, _, _ = jogo
    vistas = [partida.situacao]
    partida.comecar()
    vistas.append(partida.situacao)
    partida.encerrar()
    assert [*vistas, partida.situacao] == ["marcada", "em andamento", "encerrada"]


def test_etapa3_nao_pula_nem_volta(jogo):
    partida, _, _ = jogo
    with pytest.raises(ValueError):
        partida.encerrar()
    partida.comecar()
    partida.encerrar()
    with pytest.raises(ValueError):
        partida.comecar()


def test_etapa3_gols(jogo):
    partida, ana, bia = jogo
    partida.comecar()
    partida.marcar_gol(ana, 3)
    partida.marcar_gol(bia, 7)
    partida.marcar_gol(ana, 12)
    assert (partida.gols_de(partida.casa), partida.gols_de(partida.visitante)) == (2, 1)


def test_etapa3_gol_so_em_andamento(jogo):
    partida, ana, _ = jogo
    with pytest.raises(ValueError):
        partida.marcar_gol(ana, 1)
    partida.comecar()
    partida.encerrar()
    with pytest.raises(ValueError):
        partida.marcar_gol(ana, 41)
    assert partida.gols_de(partida.casa) == 0


def test_etapa3_jogador_de_fora(jogo):
    partida, _, _ = jogo
    de_fora = futsal.Time("Roxo").inscrever("Caio", 10)
    partida.comecar()
    with pytest.raises(ValueError):
        partida.marcar_gol(de_fora, 5)


def test_etapa4_vencedor(jogo):
    partida, ana, _ = jogo
    partida.comecar()
    partida.marcar_gol(ana, 3)
    with pytest.raises(ValueError):
        partida.vencedor()
    partida.encerrar()
    assert partida.vencedor() is partida.casa


def test_etapa4_empate(torneio):
    camp, partida, _ = torneio
    partida.comecar()
    partida.encerrar()
    assert partida.vencedor() is None
    assert (camp.pontos(partida.casa), camp.pontos(partida.visitante)) == (1, 1)


def test_etapa4_pontos_em_duas_partidas(torneio):
    camp, ida, ana = torneio
    volta = camp.marcar(ida.visitante, ida.casa)
    for partida in (ida, volta):
        partida.comecar()
    ida.marcar_gol(ana, 3)
    for partida in (ida, volta):
        partida.encerrar()
    assert (camp.pontos(ida.casa), camp.pontos(ida.visitante)) == (4, 1)


def test_etapa4_partida_aberta_nao_conta(torneio):
    camp, partida, ana = torneio
    partida.comecar()
    partida.marcar_gol(ana, 3)
    assert camp.pontos(partida.casa) == 0
