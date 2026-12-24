from pastas import formatar_bytes, tamanho_pasta


def test_tamanho_com_subpastas(tmp_path):
    (tmp_path / "a.txt").write_text("12345")
    sub = tmp_path / "fotos"
    sub.mkdir()
    (sub / "b.txt").write_text("123")
    (sub / "c.txt").write_text("12")
    assert tamanho_pasta(tmp_path) == 10


def test_pasta_vazia(tmp_path):
    assert tamanho_pasta(tmp_path) == 0


def test_formatar_bytes():
    assert formatar_bytes(500) == "500.0 B"
    assert formatar_bytes(2048) == "2.0 KB"
