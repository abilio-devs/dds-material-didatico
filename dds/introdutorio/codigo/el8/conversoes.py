"""Capítulo EL8, Passo 1: conversão entre escalas de temperatura."""


def c_para_f(celsius):
    """Converte graus Celsius em graus Fahrenheit."""
    return celsius * 9 / 5 + 32


def c_para_k(celsius):
    """Converte graus Celsius em kelvin."""
    return celsius + 273.15


def f_para_c(fahrenheit):
    """Converte graus Fahrenheit em graus Celsius."""
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    for c in [0, 18, 27, 100]:
        print(f"{c:5.1f} °C = {c_para_f(c):5.1f} °F = {c_para_k(c):6.2f} K")
