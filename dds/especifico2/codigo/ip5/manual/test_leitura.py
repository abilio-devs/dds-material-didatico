from leitura import dificeis, frases, limpar, longas, sem_imagem_descrita


def test_separa_pelo_ponto():
    assert frases("Escreva a sala. Escolha Abrir.") == ["Escreva a sala.", "Escolha Abrir."]


def test_o_numero_do_passo_nao_e_frase():
    assert frases("1. Escreva a sala.\n12. Anote o número.") == ["Escreva a sala.", "Anote o número."]


def test_fim_de_linha_tambem_acaba_a_frase():
    assert frases("Você precisa de:\n\nusuário e senha") == ["Você precisa de:", "usuário e senha"]


def test_ponto_no_meio_do_endereco_nao_acaba_a_frase():
    assert frases("Abra help.exemplo.br no celular.") == ["Abra help.exemplo.br no celular."]


def test_exatamente_no_limite_nao_e_longa():
    vinte = " ".join(["palavra"] * 20) + "."
    assert longas(vinte) == []
    assert longas("mais " + vinte) == ["mais " + vinte]


def test_palavra_da_equipe_sem_ligar_para_maiuscula():
    assert dificeis("O Backend pede login. Faça o login.") == ["backend", "login"]


def test_pedaco_de_palavra_nao_conta():
    assert dificeis("O interfaceamento da registradora") == []


def test_imagem_sem_descricao():
    assert sem_imagem_descrita("![](a.png) ![A tela da fila](b.png)") == 1


def test_o_que_nao_se_le_em_voz_alta_sai():
    assert limpar("# Título\n\nAbra o **sistema**.\n| a | b |").strip() == "Abra o sistema."
