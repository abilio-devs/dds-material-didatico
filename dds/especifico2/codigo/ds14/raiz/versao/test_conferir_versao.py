import json

from conferir_versao import SECOES, caminhos_quebrados, secoes_que_faltam, segredos_no_git, versoes_diferentes

POM = """<project>
  <parent><artifactId>spring-boot-starter-parent</artifactId><version>4.2.1</version></parent>
  <artifactId>helpdesk-api</artifactId><version>{}</version>
</project>"""


def projeto(raiz, pom="2.0.0", tela="2.0.0", mudancas="2.0.0"):
    for pasta in ("api", "tela"):
        (raiz / pasta).mkdir()
    (raiz / "api/pom.xml").write_text(POM.format(pom), encoding="utf-8")
    (raiz / "tela/package.json").write_text(json.dumps({"version": tela}), encoding="utf-8")
    (raiz / "CHANGELOG.md").write_text(f"# Mudanças\n\n## [{mudancas}] - 2027-11-26\n\n## [1.0.0]\n", encoding="utf-8")
    return raiz


def test_tudo_igual_nao_reclama(tmp_path):
    assert versoes_diferentes(projeto(tmp_path), "2.0.0") == []


def test_diz_onde_a_versao_e_outra(tmp_path):
    problemas = versoes_diferentes(projeto(tmp_path, pom="2.1.0-SNAPSHOT", mudancas="1.0.0"), "2.0.0")
    assert len(problemas) == 2
    assert "api/pom.xml" in problemas[0] and "2.1.0-SNAPSHOT" in problemas[0]


def test_secao_que_falta_e_secao_vazia():
    leiame = "# Help Desk\n" + "".join(f"\n## {nome}\n\nTexto.\n" for nome in SECOES)
    assert secoes_que_faltam(leiame) == []
    assert len(secoes_que_faltam(leiame.replace("## Equipe", "## Time"))) == 1
    vazia = secoes_que_faltam(leiame.replace("## Licença\n\nTexto.\n", "## Licença\n\n"))
    assert len(vazia) == 1 and "Licença" in vazia[0]


def test_link_que_nao_leva_a_nada(tmp_path):
    (tmp_path / "tela.png").write_text("", encoding="utf-8")
    leiame = "![A fila](tela.png) [plano](docs/plano.md) [site](https://exemplo.br) [topo](#topo) [m](CHANGELOG.md#200)"
    problemas = caminhos_quebrados(tmp_path, leiame)
    assert len(problemas) == 2
    assert "docs/plano.md" in problemas[0]


def test_segredo_no_git():
    problemas = segredos_no_git(["README.md", "api/.env", "sensor/.env.exemplo", "chave.pem"])
    assert len(problemas) == 2
