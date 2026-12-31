"""Confere a oficina do teatro. Precisa do janela.py nesta pasta e do virada.py do Passo 3, na pasta virada."""
import json
import sys

sys.path.append("../virada")


def conta():
    from janela import ler, melhor, sem_medida
    m = ler("movimento.csv")
    quarta = {("quarta", h): v for h, v in [(10, 4), (11, 2), (12, 3), (14, 3), (15, 5)]}
    yield "lê o arquivo", len(m) == 71 and m[("terça", 10)] == 6
    yield "acha a hora sem medida", sem_medida(m) == [("quarta", 13)]
    yield "acha a melhor janela", melhor(m, 3) == ("quarta", 10, 9)
    yield "hora sem medida não vale zero", melhor(quarta, 4) is None


def plano():
    from virada import avisos, horarios
    with open("roteiro.json", encoding="utf-8") as arquivo:
        roteiro = json.load(arquivo)
    quando = {e["o_que"]: horarios(roteiro)[e["id"]] for e in roteiro["etapas"]}
    yield "o plano não tem avisos", avisos(roteiro) == []
    yield "a volta continua com 25 minutos", roteiro["volta_minutos"] == 25
    yield "começa às 10h e acaba até as 13h", (roteiro["inicio"], roteiro["fim"]) == ("10:00", "13:00")
    yield "a conferência da sexta continua no plano", any("sexta" in nome for nome in quando)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    certas = 0
    for parte in (conta, plano):
        try:
            for nome, passou in parte():
                certas += passou
                print("ok    " if passou else "FALTA ", nome)
        except Exception as erro:
            print("FALTA  a parte", parte.__name__, "parou em:", type(erro).__name__, erro)
    print(f"\n{certas} de 8")
