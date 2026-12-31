"""Confere a oficina. Precisa do painel.py, do seu test_painel.py e do seu NOTAS.md nesta pasta."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import painel

AQUI = Path(__file__).parent
TECNICAS = ["none", "função", "variável", "bug", "if ", "pytest", "commit"]


def chamadas(tipos, vezes):
    p = painel.Painel()
    for tipo in tipos:
        p.retirar(tipo)
    return [p.chamar() for _ in range(vezes)]


def rodar_testes(qual):
    """Roda o test_painel.py contra um dos dois painéis, numa pasta à parte. 0 = passou, 1 = um teste falhou."""
    if not (AQUI / "test_painel.py").exists():
        return None
    with tempfile.TemporaryDirectory() as pasta:
        shutil.copy(AQUI / qual, Path(pasta) / "painel.py")
        shutil.copy(AQUI / "test_painel.py", pasta)
        ambiente = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        return subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=pasta, env=ambiente, capture_output=True).returncode


def provas():
    notas = (AQUI / "NOTAS.md").read_text(encoding="utf-8").lower() if (AQUI / "NOTAS.md").exists() else ""
    yield "três normais seguidas são chamadas", chamadas("NNN", 3) == ["N001", "N002", "N003"]
    yield "uma preferencial sozinha é chamada", chamadas("P", 1) == ["P001"]
    yield "a ordem combinada continua: duas e uma", chamadas("NNNNPP", 6) == ["N001", "N002", "P005", "N003", "N004", "P006"]
    yield "sem ninguém, não chama ninguém", chamadas("", 1) == [None]
    yield "os seus testes passam no painel consertado", rodar_testes("painel.py") == 0
    yield "os seus testes falham no painel com defeito", rodar_testes("painel_defeito.py") == 1
    yield "a versão nova é a 1.4.3", painel.VERSAO == "1.4.3"
    yield "o NOTAS.md existe e serve para quem não programa", len(notas) >= 80 and not any(t in notas for t in TECNICAS)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    certas = 0
    for nome, passou in provas():
        certas += bool(passou)
        print("ok    " if passou else "FALTA ", nome)
    print(f"\n{certas} de 8")
