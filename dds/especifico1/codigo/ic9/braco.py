"""A geometria do braço, visto de cima. Medidas em milímetros, e ângulos em graus."""
from math import acos, atan2, cos, degrees, hypot, radians, sin

L1, L2 = 300, 200      # comprimento de cada parte do braço


def onde(junta1, junta2):
    """Direta: com as juntas nestes ângulos, onde está a ponta? Devolve (x, y)."""
    return 0.0, 0.0


def angulos(x, y, lado=1):
    """Inversa: que ângulos levam a ponta até (x, y)? None se não alcança. lado: 1 ou -1, para onde o cotovelo dobra."""
    d = hypot(x, y)
    # falta: o braço não alcança mais longe que L1 + L2, nem mais perto que L1 - L2
    junta2 = lado * acos((d * d - L1 * L1 - L2 * L2) / (2 * L1 * L2))
    junta1 = atan2(y, x) - atan2(L2 * sin(junta2), L1 + L2 * cos(junta2))
    return degrees(junta1), degrees(junta2)


def no_caminho(inicio, fim, fracao):
    """O ponto a uma fração do caminho: 0 é o início, 1 é o fim. Vale para duas ou mais medidas."""
    return inicio


def duracao(inicio, fim, maximos, vel):
    """Quanto tempo leva, se todas as juntas chegam juntas? Manda a mais demorada. vel vai de 1 a 100 (%)."""
    return 0.0
