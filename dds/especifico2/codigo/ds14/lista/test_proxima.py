import pytest

from proxima import proxima


def test_so_correcao_muda_o_ultimo():
    assert proxima("1.4.2", ["corrige", "corrige"]) == "1.4.3"


def test_novidade_muda_o_do_meio_e_zera_o_ultimo():
    assert proxima("1.4.2", ["corrige", "acrescenta"]) == "1.5.0"


def test_quebra_muda_o_primeiro_e_zera_os_outros():
    assert proxima("1.4.2", ["acrescenta", "quebra", "corrige"]) == "2.0.0"


def test_nove_nao_vira_zero():
    assert proxima("1.9.9", ["acrescenta"]) == "1.10.0"


def test_sem_mudanca_nao_ha_versao():
    with pytest.raises(ValueError):
        proxima("1.4.2", [])
