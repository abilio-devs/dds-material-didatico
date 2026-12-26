"""Contas com endereços IPv4, com os bits do capítulo IC2."""


def para_numero(ip):
    """'10.10.0.2' vira um número só, de 32 bits."""
    a, b, c, d = (int(parte) for parte in ip.split("."))
    return a << 24 | b << 16 | c << 8 | d


def para_texto(numero):
    return ".".join(str(numero >> casas & 255) for casas in (24, 16, 8, 0))


def mascara(prefixo):
    """/24 vira 255.255.255.0: 24 bits ligados à esquerda, e o resto desligado. Devolve o número."""
    return 0


def rede_de(ip, prefixo):
    """O endereço da rede: o IP com os bits do aparelho zerados. Devolve o texto."""
    return ip


def mesma_rede(ip1, ip2, prefixo):
    return False


def cabem(prefixo):
    """Quantos aparelhos cabem. O primeiro e o último endereço são reservados."""
    return 0


if __name__ == "__main__":
    for ip, prefixo in (("10.10.0.2", 24), ("10.20.2.70", 26), ("192.168.1.200", 25)):
        print(f"{ip}/{prefixo}: rede {rede_de(ip, prefixo)}, cabem {cabem(prefixo)}")
