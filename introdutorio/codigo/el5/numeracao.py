"""Contar de 0 a 15 em decimal, binário e hexadecimal (capítulo EL5)."""

print("dec  bin   hex")
for n in range(16):
    print(f"{n:3}  {n:04b}  {n:X}")
