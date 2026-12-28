"""A cena que o espiar.py observa. Só entra no desenho o que acontece dentro de cena()."""
from datetime import datetime

import helpdesk as hd

OITO = datetime(2027, 4, 5, 8, 0)
desk = hd.HelpDesk()
denise = hd.Solicitante("Denise", "Professores")
pc12 = hd.Equipamento("PC-12", "computador")


def cena():
    """Dois pedidos para o mesmo computador."""
    desk.abrir(denise, "Lab 2", "Não liga", "média", OITO, pc12)
    desk.abrir(denise, "Lab 2", "Continua sem ligar", "média", OITO, pc12)
