"""Confere a oficina. Precisa do respostas.json, do RELATORIO.md e do PASSAGEM.md nesta pasta."""
import hashlib
import json
import re
import sys

# Os resumos das respostas certas. Dá para conferir com eles, e não dá para ler neles.
CERTAS = {
    "contadas": "68dc74c8de",
    "de_fora": "e1041b14a6",
    "mais_ocorrencias": "8ebde0fd6d",
    "pior_por_100_passeios": "25712d4d21",
    "taxa_do_pior": "652cefa596",
    "metade_dos_minutos": "fb6055abb0",
    "motivo_que_mais_toma_tempo_sem_o_caso_raro": "8741f5ae7b"
}


def confere(respostas, campo):
    valor = respostas[campo]
    valor = " ".join(valor.lower().split()) if isinstance(valor, str) else float(valor)
    return hashlib.sha256(f"{campo}={valor}".encode()).hexdigest()[:10] == CERTAS[campo]


def provas(r, relatorio, passagem):
    yield "as ocorrências contadas e as que ficaram de fora", confere(r, "contadas") and confere(r, "de_fora")
    yield "quem mais aparece", confere(r, "mais_ocorrencias")
    yield "quem mais aparece para cada 100 passeios, e quanto", confere(r, "pior_por_100_passeios") and confere(r, "taxa_do_pior")
    yield "a metade dos minutos parados", confere(r, "metade_dos_minutos")
    yield "o motivo que mais toma tempo, sem o caso raro", confere(r, "motivo_que_mais_toma_tempo_sem_o_caso_raro")
    yield "o relatório tem três melhorias numeradas, cada uma com número", len(re.findall(r"^[123]\..*\d", relatorio, flags=re.M)) == 3
    yield "o relatório não acusa ninguém pelo nome", not re.search(r"\b(beto|rosa)\b", relatorio, flags=re.I) and len(relatorio) > 200
    yield "a passagem serve para o sobrinho", len(passagem) > 200 and passagem.count("\n- ") >= 4


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        with open("respostas.json", encoding="utf-8-sig") as a, open("RELATORIO.md", encoding="utf-8") as b, open("PASSAGEM.md", encoding="utf-8") as c:
            respostas, relatorio, passagem = json.load(a), b.read(), c.read()
        certas = 0
        for nome, passou in provas(respostas, relatorio, passagem):
            certas += bool(passou)
            print("ok    " if passou else "FALTA ", nome)
        print(f"\n{certas} de 8")
    except FileNotFoundError as erro:
        print("FALTA  o arquivo", erro.filename)
    except KeyError as erro:
        print("FALTA  a resposta", erro)
