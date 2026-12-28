"""Confere um modelo lógico escrito em JSON e mostra as tabelas na notação do livro.

Rode: python conferir_logico.py logico.json
  ou: python conferir_logico.py logico.json --conceitual modelo.json
Com --conceitual, o programa também confere se a conversão do diagrama
(o modelo.json do BD2) para tabelas seguiu as regras.
Cada linha começa com OK, ATENÇÃO (vale olhar de novo) ou FALTA (está errado).
Boa prática conferida: o nome da FK termina com o nome da tabela de onde ela vem
(matricula_tecnico, numero_chamado); se não terminar, o programa avisa com ATENÇÃO.
"""
import json
import re
import sys

NOME_VALIDO = re.compile(r"^[a-z][a-z0-9_]*$")  # minúsculas, sem acento, snake_case
NUMERADA = re.compile(r"^([a-z_]+?)_?(\d+)$")  # telefone1, curso_2...


def carregar(caminho):
    """Lê um modelo do arquivo JSON (como no capítulo LP10)."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def fks(tabela):
    """Dicionário coluna -> tabela apontada (vazio se não houver FK)."""
    return tabela.get("fk", {})


def nome_de_fk(pk, alvo):
    """Nome sugerido para a FK: a PK de alvo com o sufixo _alvo (matricula -> matricula_tecnico,
    nivel -> nivel_prioridade).

    Se a PK já termina com o nome da tabela (id_usuario em usuario), fica como está.
    """
    if pk.endswith("_" + alvo):
        return pk
    return f"{pk}_{alvo}"


def sufixo_certo(coluna, alvo):
    """A FK diz de onde vem? O nome termina com _alvo, sempre."""
    return coluna.endswith("_" + alvo)


def pk_simples(logico, nome):
    """A PK de uma coluna da tabela, ou None (tabela que não existe ou PK composta)."""
    pk = logico["tabelas"].get(nome, {}).get("pk", [])
    return pk[0] if len(pk) == 1 else None


# ---------- estrutura: PK, FK e nomes ----------

def conferir_nomes(logico):
    nomes = list(logico["tabelas"])
    for tabela in logico["tabelas"].values():
        nomes += tabela["colunas"]
    ruins = sorted({nome for nome in nomes if not NOME_VALIDO.match(nome)})
    if ruins:
        return ["FALTA: nomes fora do padrão (minúsculas, sem acento, _): " + ", ".join(ruins)]
    return ["OK: todos os nomes em minúsculas, sem acento e sem espaço"]


def conferir_tabelas(logico):
    """Toda tabela com PK; toda FK numa coluna que existe e apontando para tabela que existe."""
    mensagens = []
    tabelas = logico["tabelas"]
    for nome, tabela in tabelas.items():
        pk, colunas = tabela.get("pk", []), tabela["colunas"]
        if not pk:
            mensagens.append(f"FALTA: {nome} não tem PK. Tabela sem PK é erro de projeto")
        elif not set(pk) <= set(colunas):
            mensagens.append(f"FALTA: a PK de {nome} não está na lista de colunas")
        else:
            mensagens.append(f"OK: {nome} tem PK: {' + '.join(pk)}")
        for coluna, alvo in fks(tabela).items():
            if coluna not in colunas:
                mensagens.append(f"FALTA: em {nome}, a FK {coluna} não está na lista de colunas")
            elif alvo not in tabelas:
                mensagens.append(f"FALTA: em {nome}, a FK {coluna} aponta para {alvo}, "
                                 "que não existe")
            elif len(tabelas[alvo].get("pk", [])) != 1:
                mensagens.append(f"ATENÇÃO: em {nome}, a FK {coluna} aponta para {alvo}, "
                                 "que tem PK composta. Neste livro, a FK aponta para PK de uma coluna")
            elif not sufixo_certo(coluna, alvo):
                sugestao = nome_de_fk(tabelas[alvo]["pk"][0], alvo)
                mensagens.append(f"ATENÇÃO: em {nome}, o nome da FK {coluna} não diz de que "
                                 f"tabela ela vem. Boa prática: termine com _{alvo} "
                                 f"({sugestao})")
        # FK esquecida: a coluna tem o nome da PK de outra tabela (com ou sem o sufixo),
        # mas não está marcada como FK
        for coluna in colunas:
            if coluna in fks(tabela) or pk == [coluna]:  # a própria PK não aponta para fora
                continue
            for outra in tabelas:
                pk_outra = pk_simples(logico, outra)
                if outra != nome and pk_outra and coluna in (pk_outra, nome_de_fk(pk_outra, outra)):
                    mensagens.append(f"FALTA: em {nome}, a coluna {coluna} parece apontar para "
                                     f"{outra}, mas não está marcada como FK")
    return mensagens


# ---------- 1FN: um valor por célula ----------

def conferir_1fn(logico):
    mensagens = []
    for nome, tabela in logico["tabelas"].items():
        prefixos = {}
        for coluna in tabela["colunas"]:
            achou = NUMERADA.match(coluna)
            if achou:
                prefixos.setdefault(achou.group(1), []).append(coluna)
        for colunas in prefixos.values():
            if len(colunas) >= 2:
                mensagens.append(f"FALTA (1FN): em {nome}, colunas numeradas "
                                 f"{', '.join(colunas)}. Valor que se repete vira linha, "
                                 "não coluna")
        for linha in tabela.get("exemplo", []):
            for coluna, valor in linha.items():
                if coluna not in tabela["colunas"]:
                    mensagens.append(f"FALTA: o exemplo de {nome} tem a coluna {coluna}, "
                                     "que não está na tabela")
                elif isinstance(valor, list) or (isinstance(valor, str) and ";" in valor):
                    mensagens.append(f"FALTA (1FN): em {nome}, a célula {coluna} = {valor} "
                                     "guarda mais de um valor")
    return mensagens


# ---------- 2FN e 3FN: quem determina quem ----------

def apelidos(logico, nome):
    """Nome -> coluna da tabela. Cada coluna atende pelo próprio nome; a FK atende
    também pelo nome da PK para onde aponta (cpf_cliente guarda o cpf do cliente) e pelo
    nome da tabela apontada (nivel_prioridade guarda a prioridade do chamado); e a PK de uma
    coluna atende pelo nome da própria tabela (em prioridade, o nivel é a prioridade)."""
    tabela = logico["tabelas"][nome]
    nomes = {}
    pk_daqui = pk_simples(logico, nome)
    if pk_daqui:
        nomes[nome] = pk_daqui
    for coluna, alvo in fks(tabela).items():
        pk_alvo = pk_simples(logico, alvo)
        if pk_alvo and coluna in tabela["colunas"]:
            nomes[alvo] = coluna
            nomes[pk_alvo] = coluna
    for coluna in tabela["colunas"]:
        nomes[coluna] = coluna
    return nomes


def conferir_dependencias(logico):
    """Cada dependência declarada pelo aluno: 'de' determina 'para'."""
    mensagens = []
    tabelas = logico["tabelas"]
    todas = {apelido for nome in tabelas for apelido in apelidos(logico, nome)}
    for dep in logico.get("dependencias", []):
        de, para = dep["de"], dep["para"]
        seta = f"{' + '.join(de)} → {', '.join(para)}"
        verbo = "dependem" if len(para) > 1 else "depende"
        sumiram = [c for c in de + para if c not in todas]
        if sumiram:
            mensagens.append(f"FALTA: {seta}: a coluna {', '.join(sumiram)} sumiu do modelo")
            continue
        onde = [n for n in tabelas if set(de + para) <= set(apelidos(logico, n))]
        if not onde:
            mensagens.append(f"ATENÇÃO: {seta}: nenhuma tabela tem essas colunas juntas. "
                             "Onde o banco guarda essa regra?")
        for nome in onde:
            pk = set(tabelas[nome].get("pk", []))
            de_aqui = {apelidos(logico, nome)[c] for c in de}
            if pk <= de_aqui:
                mensagens.append(f"OK: {seta} mora em {nome}, onde quem manda é a PK")
            elif de_aqui < pk:
                mensagens.append(f"FALTA (2FN): em {nome}, {', '.join(para)} {verbo} só de "
                                 f"{' + '.join(de)}, um pedaço da PK (dependência parcial)")
            else:
                mensagens.append(f"FALTA (3FN): em {nome}, {', '.join(para)} {verbo} de "
                                 f"{' + '.join(de)}, que não é a PK (dependência transitiva)")
    return mensagens


# ---------- conversão: o diagrama do BD2 virou estas tabelas? ----------

def fk_entre(logico, de, para):
    """Colunas da tabela 'de' que são FK para a tabela 'para'."""
    tabela = logico["tabelas"].get(de)
    if not tabela:
        return []
    return [c for c, alvo in fks(tabela).items() if alvo == para]


def alcancaveis(logico, nome):
    """Colunas da tabela e das tabelas que ela aponta por FK (um passo). O nome da tabela
    apontada também conta: o atributo prioridade do chamado virou a FK para prioridade."""
    tabela = logico["tabelas"][nome]
    colunas = set(tabela["colunas"])
    for alvo in fks(tabela).values():
        if alvo in logico["tabelas"]:
            colunas |= set(logico["tabelas"][alvo]["colunas"]) | {alvo}
    return colunas


def sugerida(conceitual, entidade):
    """Nome sugerido para a FK que aponta para a entidade, a partir do identificador."""
    ident = conceitual["entidades"].get(entidade, {}).get("identificador", [])
    return nome_de_fk(ident[0], entidade) if len(ident) == 1 else f"a PK de {entidade}"


def conferir_conversao(logico, conceitual):
    mensagens = []
    tabelas = logico["tabelas"]
    entidades = conceitual["entidades"]
    for nome, ent in entidades.items():
        if nome not in tabelas:
            mensagens.append(f"FALTA: a entidade {nome} não virou tabela")
            continue
        pk = tabelas[nome].get("pk", [])
        dona = ent.get("fraca_de")
        if dona:
            ligacao = fk_entre(logico, nome, dona)
            if ligacao and set(ligacao[:1] + ent["identificador"]) <= set(pk):
                mensagens.append(f"OK: {nome} (fraca) tem PK composta: {' + '.join(pk)}")
            else:
                mensagens.append(f"FALTA: {nome} é fraca: a PK precisa da FK para {dona} "
                                 f"({sugerida(conceitual, dona)}) "
                                 f"mais {' + '.join(ent['identificador'])}")
        elif pk == ent["identificador"]:
            mensagens.append(f"OK: a entidade {nome} virou a tabela {nome}")
        else:
            mensagens.append(f"FALTA: a PK de {nome} deveria ser o identificador: "
                             f"{' + '.join(ent['identificador'])}")
        perto = alcancaveis(logico, nome)
        for atributo in ent["atributos"]:
            if atributo not in perto:
                mensagens.append(f"FALTA: o atributo {atributo} de {nome} sumiu "
                                 "(não está na tabela nem numa tabela ligada por FK)")
        for multi in ent.get("multivalorados", []):
            if multi in tabelas[nome]["colunas"]:
                mensagens.append(f"FALTA (1FN): {multi} dentro de {nome}: uma célula não "
                                 "guarda vários valores. Crie uma tabela para ele")
                continue
            casa = [t for t in tabelas if fk_entre(logico, t, nome)
                    and multi in tabelas[t].get("pk", [])]
            if casa:
                mensagens.append(f"OK: o multivalorado {multi} virou a tabela {casa[0]}")
            else:
                mensagens.append(f"FALTA: o multivalorado {multi} de {nome} precisa de uma "
                                 f"tabela com FK para {nome} ({sugerida(conceitual, nome)}) "
                                 f"e {multi} na PK")
    for rel in conceitual["relacionamentos"]:
        mensagens += conferir_relacionamento(logico, conceitual, rel)
    sobrando = [t for t in tabelas if t not in entidades and not eh_associativa(logico, conceitual, t)]
    for nome in sobrando:
        mensagens.append(f"ATENÇÃO: a tabela {nome} não vem do diagrama. Se ela nasceu da "
                         "normalização, ponha a entidade no modelo.json também")
    return mensagens


def associativa_de(logico, a, b):
    """Tabela (fora de a e b) com FK para a e para b, as duas dentro da PK."""
    for nome, tabela in logico["tabelas"].items():
        if nome in (a, b):
            continue
        fa, fb = fk_entre(logico, nome, a), fk_entre(logico, nome, b)
        pk = set(tabela.get("pk", []))
        if fa and fb and fa[0] in pk and fb[0] in pk:
            return nome
    return None


def eh_associativa(logico, conceitual, nome):
    """A tabela é de um N:N ou de um multivalorado do diagrama?"""
    for rel in conceitual["relacionamentos"]:
        if rel.get("cardinalidade") == ["N", "N"] and associativa_de(logico, *rel["liga"]) == nome:
            return True
    for ent_nome, ent in conceitual["entidades"].items():
        for multi in ent.get("multivalorados", []):
            if fk_entre(logico, nome, ent_nome) and multi in logico["tabelas"][nome].get("pk", []):
                return True
    return False


def conferir_relacionamento(logico, conceitual, rel):
    a, b = rel["liga"]
    card = rel.get("cardinalidade", [])
    nome = rel["nome"]
    if card == ["N", "N"]:
        tabela = associativa_de(logico, a, b)
        if not tabela:
            return [(f"FALTA: {nome} (N:N) sem tabela associativa: crie uma tabela com as "
                     f"PKs de {a} e {b} como FK ({sugerida(conceitual, a)} e "
                     f"{sugerida(conceitual, b)}), as duas na PK")]
        faltam = [x for x in rel.get("atributos", []) if x not in logico["tabelas"][tabela]["colunas"]]
        if faltam:
            return [f"FALTA: o atributo {', '.join(faltam)} de {nome} deve morar em {tabela}"]
        return [(f"OK: {nome} (N:N) virou a tabela {tabela}, "
                 f"PK {' + '.join(logico['tabelas'][tabela]['pk'])}")]
    if card in (["1", "N"], ["N", "1"]):
        um, muitos = (a, b) if card == ["1", "N"] else (b, a)
        certo = fk_entre(logico, muitos, um)
        if certo:
            return [f"OK: {nome} (1:N): a FK {certo[0]} em {muitos} aponta para {um}"]
        if fk_entre(logico, um, muitos):
            return [(f"FALTA: {nome} (1:N) com a FK no lado errado: ela mora em {muitos}, "
                     "o lado N")]
        return [(f"FALTA: {nome} (1:N) sem FK: {muitos} precisa de uma coluna que aponte para "
                 f"{um} ({sugerida(conceitual, um)})")]
    if fk_entre(logico, a, b) or fk_entre(logico, b, a):
        return [f"OK: {nome} (1:1) virou FK"]
    return [f"FALTA: {nome} (1:1) sem FK entre {a} e {b}"]


# ---------- resumo e notação ----------

def resumo(logico):
    tabelas = logico["tabelas"].values()
    total_fk = sum(len(fks(t)) for t in tabelas)
    compostas = sum(1 for t in tabelas if len(t.get("pk", [])) > 1)
    deps = len(logico.get("dependencias", []))
    return (f"Resumo: {len(logico['tabelas'])} tabela(s), {total_fk} FK(s), "
            f"{compostas} PK(s) composta(s), {deps} dependência(s) declarada(s)")


def notacao(logico):
    """Uma linha por tabela: tabela(coluna PK, coluna, coluna_fk→outra)."""
    linhas = []
    for nome, tabela in logico["tabelas"].items():
        partes = []
        for coluna in tabela["colunas"]:
            texto = coluna
            if coluna in tabela.get("pk", []):
                texto += " PK"
            if coluna in fks(tabela):
                texto += "→" + fks(tabela)[coluna]
            partes.append(texto)
        linhas.append(f"{nome}({', '.join(partes)})")
    return linhas


def conferir(logico, conceitual=None):
    """Todas as mensagens, na ordem em que o programa mostra."""
    mensagens = (conferir_nomes(logico) + conferir_tabelas(logico) + conferir_1fn(logico)
                 + conferir_dependencias(logico))
    if conceitual:
        mensagens += conferir_conversao(logico, conceitual)
    return mensagens


if __name__ == "__main__":
    argumentos = sys.argv[1:]
    conceitual = None
    if "--conceitual" in argumentos:
        posicao = argumentos.index("--conceitual")
        conceitual = carregar(argumentos[posicao + 1])
        del argumentos[posicao:posicao + 2]
    logico = carregar(argumentos[0] if argumentos else "logico.json")
    for mensagem in conferir(logico, conceitual):
        print(mensagem)
    print(resumo(logico))
    print("Notação:")
    for linha in notacao(logico):
        print("  " + linha)
