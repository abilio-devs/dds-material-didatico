"""Capítulo EL10: lista de materiais (BOM), custo e orçamento de corrente."""

# Preços de exemplo, para o exercício. Corrente no pior caso, em mA.
BOM = [
    {"item": "ESP32 DevKitC", "qtd": 1, "preco": 55.00, "trilho": "USB", "ma": 240},
    {"item": "Sensor DHT22", "qtd": 1, "preco": 25.00, "trilho": "USB", "ma": 1.5},
    {"item": "LDR 5 mm + resistor 10 kΩ", "qtd": 1, "preco": 2.00, "trilho": "USB", "ma": 0.33},
    {"item": "LED vermelho + resistor 220 Ω", "qtd": 1, "preco": 1.00, "trilho": "USB", "ma": 6},
    {"item": "Transistor BC548 + resistor 1 kΩ", "qtd": 1, "preco": 1.00, "trilho": "USB", "ma": 2.6},
    {"item": "Relé 5 V + diodo 1N4007", "qtd": 1, "preco": 8.00, "trilho": "5V", "ma": 71},
    {"item": "Ventilador 5 V (partida)", "qtd": 1, "preco": 20.00, "trilho": "5V", "ma": 450},
    {"item": "Fonte 5 V 1 A", "qtd": 1, "preco": 25.00, "trilho": "-", "ma": 0},
    {"item": "Protoboard + jumpers", "qtd": 1, "preco": 20.00, "trilho": "-", "ma": 0},
]

LIMITES_MA = {"USB": 500, "5V": 1000}  # porta USB 2.0 e fonte de 5 V e 1 A
USO_MAXIMO = 0.8  # regra da bancada: no máximo 80% da fonte


def custo_total(bom):
    """Soma quantidade × preço de cada item."""
    total = 0
    for linha in bom:
        total = total + linha["qtd"] * linha["preco"]
    return total


def corrente_por_trilho(bom):
    """Devolve um dicionário {trilho: corrente total em mA}, sem o trilho "-"."""
    soma = {}
    for linha in bom:
        trilho = linha["trilho"]
        if trilho == "-":
            continue
        soma[trilho] = soma.get(trilho, 0) + linha["qtd"] * linha["ma"]
    return soma


def fonte_aguenta(corrente_ma, limite_ma):
    """True se a corrente usa no máximo 80% do limite da fonte."""
    return corrente_ma <= limite_ma * USO_MAXIMO


if __name__ == "__main__":
    print(f"Custo estimado: R$ {custo_total(BOM):.2f}")
    for trilho, ma in corrente_por_trilho(BOM).items():
        limite = LIMITES_MA[trilho]
        uso = ma / limite * 100
        veredito = "OK" if fonte_aguenta(ma, limite) else "NÃO AGUENTA"
        print(f"{trilho}: {ma:.1f} mA de {limite} mA ({uso:.0f}%) -> {veredito}")
