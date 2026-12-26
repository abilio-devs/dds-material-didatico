"""Confere o plano e as regras de uma pasta. Uso: python conferir_rede.py rede"""
import sys
from ipaddress import ip_address, ip_network
from pathlib import Path

from firewall import decide, ler


def conferir_plano(plano):
    """Tamanho, sobreposição, bloco e roteador."""
    problemas, redes = [], {}
    for linha in plano:
        nome = linha["nome"]
        try:
            redes[nome] = ip_network(linha["rede"])
            roteador = ip_address(linha["roteador"])
        except ValueError as erro:
            problemas.append(f"{nome}: {erro}")
            continue
        cabem = redes[nome].num_addresses - 3  # tira o da rede, o de aviso geral e o do roteador
        if cabem < int(linha["precisa"]):
            problemas.append(f"{nome}: precisa de {linha['precisa']} endereços, e sobram {cabem}")
        if roteador not in redes[nome].hosts():
            problemas.append(f"{nome}: o roteador {roteador} está fora da rede {redes[nome]}")
        if not redes[nome].subnet_of(ip_network(linha["bloco"])):
            problemas.append(f"{nome}: {redes[nome]} está fora do bloco {linha['bloco']}")
    nomes = list(redes)
    for i, a in enumerate(nomes):
        for b in nomes[i + 1:]:
            if redes[a].overlaps(redes[b]):
                problemas.append(f"{a} e {b} usam os mesmos endereços")
    return problemas


def conferir_regras(regras, casos):
    problemas = []
    for caso in casos:
        veio = decide(regras, caso["origem"], caso["destino"], int(caso["porta"]))
        if veio != caso["esperado"]:
            problemas.append(f"{caso['origem']} para {caso['destino']}, porta {caso['porta']}: "
                             f"{veio}, e o certo é {caso['esperado']} ({caso['pedido']})")
    for regra in regras:
        if not regra["motivo"].strip():
            problemas.append(f"regra {regra['origem']} para {regra['destino']}: falta o motivo")
    return problemas


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python conferir_rede.py PASTA")
    pasta = Path(sys.argv[1])
    achados = conferir_plano(ler(pasta / "plano.csv")) + conferir_regras(ler(pasta / "regras.csv"), ler(pasta / "casos.csv"))
    print("\n".join(achados) if achados else "OK: todos cabem, ninguém se mistura, e só passa o que foi pedido")
    sys.exit(1 if achados else 0)
