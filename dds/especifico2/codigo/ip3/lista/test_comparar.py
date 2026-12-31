"""O que está no painel é o que o registro diz? Cada lado é um dicionário de nome e valor."""
from comparar import comparar

REGISTRO = {"PORT": "10000", "TZ": "America/Sao_Paulo", "BANCO_SENHA": "***", "ENDERECO": "0.0.0.0"}


def test_tudo_igual():
    assert comparar(REGISTRO, dict(REGISTRO)) == []


def test_faltou_um():
    painel = {k: v for k, v in REGISTRO.items() if k != "TZ"}
    assert comparar(REGISTRO, painel) == ["TZ: está no registro e não está no painel"]


def test_sobrou_um():
    assert comparar(REGISTRO, {**REGISTRO, "TESTE": "1"}) == ["TESTE: está no painel e não está no registro"]


def test_mudou_um():
    assert comparar(REGISTRO, {**REGISTRO, "TZ": "UTC"}) == ["TZ: o registro diz America/Sao_Paulo, e o painel, UTC"]


def test_segredo_so_precisa_existir_e_nunca_aparece():
    assert comparar(REGISTRO, {**REGISTRO, "BANCO_SENHA": "kiwi-12"}) == []
    assert comparar(REGISTRO, {**REGISTRO, "BANCO_SENHA": ""}) == ["BANCO_SENHA: é segredo e está vazia no painel"]


def test_em_ordem_alfabetica():
    assert [frase.split(":")[0] for frase in comparar(REGISTRO, {})] == ["BANCO_SENHA", "ENDERECO", "PORT", "TZ"]
