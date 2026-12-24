"""Testes das regras de triagem. Rode: python testar_regras.py"""
from regras import calcular_prazo, classificar, prioridade_valida

assert classificar(True, True) == "alta"
assert classificar(True, False) == "alta"
assert classificar(False, True) == "média"
assert classificar(False, False) == "baixa"

assert calcular_prazo("alta") == 2
assert calcular_prazo("média") == 24
assert calcular_prazo("baixa") == 120

assert prioridade_valida("alta")
assert not prioridade_valida("urgente")

print("Todos os testes passaram.")
