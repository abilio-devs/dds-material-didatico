"""Simula a célula e confere o programa. Uso: python robo.py PASTA. Usa o seu braco.py. Pronto.

Lê celula.json e programa.txt da pasta, e escreve o desenho.html, para abrir no navegador.
"""
import json
import sys
from math import dist
from pathlib import Path

from braco import L1, L2, angulos, duracao, no_caminho, onde

FATIA = 0.02          # segundos entre duas fotos do movimento
TEMPO_DA_GARRA = 0.3


class Erro(Exception):
    pass


class Celula:
    def __init__(self, ficha):
        self.ficha, self.pontos = ficha, {}
        self.agora, self.vel, self.t = list(ficha["casa"]), 10, 0.0
        self.aberta, self.garra_pronta_em = True, 0.0
        self.pecas = {p["nome"]: list(p["de"]) for p in ficha["pecas"]}
        self.levando, self.anterior, self.deve_subir = None, None, None
        self.fotos, self.avisos = [], []
        self.juntas = self.inversa(*self.agora[:2])
        self.fotografar()

    def inversa(self, x, y):
        achou = angulos(x, y, self.ficha.get("lado", 1))
        if achou is None:
            raise Erro(f"({x:.0f}, {y:.0f}) está fora do alcance do braço")
        for numero, (angulo, (menor, maior)) in enumerate(zip(achou, self.ficha["limites"]), 1):
            if not menor <= angulo <= maior:
                raise Erro(f"em ({x:.0f}, {y:.0f}), a junta {numero} teria de ir a {angulo:.0f}°; o limite é de {menor} a {maior}")
        return achou

    def fotografar(self):
        x, y, z = self.agora
        if self.levando:
            self.pecas[self.levando] = [x, y, z]
        for zona in self.ficha["zonas"]:
            if zona["x"][0] <= x <= zona["x"][1] and zona["y"][0] <= y <= zona["y"][1] and z < zona["ate"]:
                raise Erro(f"aos {self.t:.1f} s, bateu em {zona['nome']}: passou a {z:.0f} mm de altura, e ela tem {zona['ate']}")
        self.fotos.append([round(self.t, 2), *(round(v, 1) for v in (x, y, z, *self.juntas)), self.levando or "",
                           {n: [round(c) for c in p] for n, p in self.pecas.items()}])

    def mover(self, destino, reta):
        ficha = self.ficha
        if not ficha["z"][0] <= destino[2] <= ficha["z"][1]:
            raise Erro(f"a altura {destino[2]:.0f} está fora do curso, de {ficha['z'][0]} a {ficha['z'][1]} mm")
        if self.t < self.garra_pronta_em - 1e-9:
            raise Erro("a garra ainda estava se mexendo: ela precisa de 0,3 s parada")
        if self.levando and self.vel > ficha["vel_com_peca"]:
            raise Erro(f"com peça na garra, o limite é VEL {ficha['vel_com_peca']}, e estava em {self.vel}")
        vertical = reta and dist(self.agora[:2], destino[:2]) <= 1
        if self.deve_subir and not (vertical and destino[2] - self.agora[2] >= 40):
            raise Erro("depois da garra, suba reto pelo menos 40 mm antes de sair")
        inicio, juntas0, juntas1 = list(self.agora), self.juntas, self.inversa(*destino[:2])
        tempo_z = duracao([inicio[2]], [destino[2]], [ficha["z_max"]], self.vel)
        if reta:
            tempo = max(dist(inicio, destino) / (ficha["reta_max"] * self.vel / 100), tempo_z)
        else:
            tempo = max(duracao(juntas0, juntas1, ficha["giro_max"], self.vel), tempo_z)
        fatias = max(1, round(tempo / FATIA))
        for i in range(1, fatias + 1):
            f = i / fatias
            antes = self.juntas
            if reta:
                self.agora = list(no_caminho(inicio, destino, f))
                self.juntas = self.inversa(*self.agora[:2])
                for numero, (a, b, maximo) in enumerate(zip(antes, self.juntas, ficha["giro_max"]), 1):
                    if abs(b - a) / (tempo / fatias) > maximo * 1.02:
                        raise Erro(f"em linha reta, a junta {numero} teria de girar a {abs(b - a) / (tempo / fatias):.0f}°/s; o máximo é {maximo}")
            else:
                self.juntas = tuple(no_caminho(juntas0, juntas1, f))
                self.agora = [*onde(*self.juntas), no_caminho([inicio[2]], [destino[2]], f)[0]]
            self.t += tempo / fatias
            self.fotografar()
        self.anterior = {"vertical": vertical, "desceu": inicio[2] - destino[2]}
        self.deve_subir = None

    def garra(self, ordem):
        if not self.anterior or not self.anterior["vertical"] or self.anterior["desceu"] < 40:
            raise Erro("chegue na peça e na caixa descendo reto, pelo menos 40 mm")
        if ordem == "fechar":
            perto = [n for n, p in self.pecas.items() if dist(p, self.agora) <= 2]
            if not perto or self.levando:
                raise Erro("fechou a garra no vazio")
            self.levando = perto[0]
        else:
            if not self.levando:
                raise Erro("abriu a garra sem ter peça")
            certo = next(p["para"] for p in self.ficha["pecas"] if p["nome"] == self.levando)
            if dist(certo, self.agora) > 2:
                raise Erro(f"largou {self.levando} em {[round(v) for v in self.agora]}, e o lugar dela é {certo}")
            self.levando = None
        self.garra_pronta_em, self.deve_subir = self.t + TEMPO_DA_GARRA, True

    def linha(self, texto):
        partes = texto.split()
        comando, resto = partes[0], partes[1:]
        if comando == "PONTO" and len(resto) == 4:
            self.pontos[resto[0]] = [float(v) for v in resto[1:]]
        elif comando == "VEL" and len(resto) == 1 and 1 <= int(resto[0]) <= 100:
            self.vel = int(resto[0])
        elif comando in ("JUNTA", "RETA") and len(resto) == 1:
            if resto[0] not in self.pontos:
                raise Erro(f"não conheço o ponto {resto[0]}")
            self.mover(self.pontos[resto[0]], comando == "RETA")
        elif comando == "GARRA" and resto in (["abrir"], ["fechar"]):
            self.garra(resto[0])
        elif comando == "ESPERA" and len(resto) == 1 and float(resto[0]) >= 0:
            for _ in range(round(float(resto[0]) / FATIA)):
                self.t += FATIA
                self.fotografar()
        else:
            raise Erro(f"não entendi: {texto}")

    def fechar_contas(self):
        faltam = [p["nome"] for p in self.ficha["pecas"] if dist(self.pecas[p["nome"]], p["para"]) > 2]
        if faltam:
            self.avisos.append(f"fora do lugar: {', '.join(faltam)}")
        if dist(self.agora, self.ficha["casa"]) > 2:
            self.avisos.append("termine na posição de casa")
        if self.t > self.ficha["ciclo_s"]:
            self.avisos.append(f"levou {self.t:.1f} s, e o pedido é {self.ficha['ciclo_s']} s")


def executar(ficha, textos):
    """Devolve a célula depois do programa, com os problemas em avisos."""
    celula = Celula(ficha)
    for numero, texto in enumerate(textos, 1):
        texto = texto.split("#")[0].strip()
        if not texto:
            continue
        try:
            celula.linha(texto)
        except (Erro, ValueError) as erro:
            celula.avisos.append(f"linha {numero}: {erro}")
            return celula
    celula.fechar_contas()
    return celula


def desenhar(celula, caminho):
    modelo = Path(__file__).with_name("desenho_modelo.html").read_text(encoding="utf-8")
    dados = {"ficha": celula.ficha, "fotos": celula.fotos, "avisos": celula.avisos, "l1": L1, "l2": L2}
    caminho.write_text(modelo.replace("/*DADOS*/null", json.dumps(dados, ensure_ascii=False)), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python robo.py PASTA")
    if dist(onde(0, 90), (L1, L2)) > 0.1 or angulos(L1 + L2 + 1, 0) is not None:
        sys.exit("O braco.py ainda não está pronto: rode python -m pytest test_braco.py")
    pasta = Path(sys.argv[1])
    resultado = executar(json.loads((pasta / "celula.json").read_text(encoding="utf-8")),
                         (pasta / "programa.txt").read_text(encoding="utf-8").splitlines())
    desenhar(resultado, pasta / "desenho.html")
    print("\n".join(resultado.avisos) if resultado.avisos else f"OK: tudo no lugar em {resultado.t:.1f} s, sem bater em nada")
    print(f"Veja o movimento em {pasta / 'desenho.html'}")
    sys.exit(1 if resultado.avisos else 0)
