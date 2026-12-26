"""Da coleta à produção: por quanto tempo a máquina trabalhou, e quanto isso rendeu."""


def tempo_em(registros, estado, fim):
    """registros: pares (segundo, estado), só das mudanças, em ordem. Cada estado vale até o próximo, e o último até `fim`."""
    return 0


def oee(planejado_s, rodando_s, ciclo_ideal_s, pecas, refugo):
    """Devolve (disponibilidade, desempenho, qualidade, oee), de 0 a 1, com 3 casas. Sem produção, zeros onde a conta não existe."""
    return (0, 0, 0, 0)
