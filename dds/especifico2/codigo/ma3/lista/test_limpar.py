from limpar import limpar


def test_texto_comum_nao_muda():
    assert limpar("Lâmpada queimada na sala 7") == "Lâmpada queimada na sala 7"


def test_menor_e_maior():
    assert limpar("5 < 6 > 4") == "5 &lt; 6 &gt; 4"


def test_os_dois_tipos_de_aspas():
    assert limpar('"a" e \'b\'') == "&quot;a&quot; e &#x27;b&#x27;"


def test_o_e_comercial_nao_estraga_os_outros():
    assert limpar("a & b < c") == "a &amp; b &lt; c"


def test_quem_digitou_o_codigo_ve_o_codigo():
    assert limpar("&lt;") == "&amp;lt;"


def test_numero_vira_texto():
    assert limpar(7) == "7"
