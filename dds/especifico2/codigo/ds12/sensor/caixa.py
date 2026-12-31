"""A caixa de saída: o aviso mora num arquivo até alguém confirmar que recebeu. Pronto."""
import json
from pathlib import Path


class Caixa:
    def __init__(self, arquivo):
        self.arquivo = Path(arquivo)
        self.avisos = json.loads(self.arquivo.read_text(encoding="utf-8")) if self.arquivo.exists() else []

    def guardar(self, aviso):
        self.avisos.append(aviso)
        self._gravar()

    def tirar_primeiro(self):
        self.avisos.pop(0)
        self._gravar()

    def _gravar(self):
        self.arquivo.write_text(json.dumps(self.avisos, indent=2), encoding="utf-8")
