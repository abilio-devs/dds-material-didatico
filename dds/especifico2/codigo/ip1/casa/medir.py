"""Mostra o que esta máquina tem. Não instala nada e não precisa de administrador.
Uso: python medir.py [porta]"""
import ctypes
import os
import platform
import shutil
import socket
import subprocess
import sys

GB = 1024 ** 3


def memoria():
    """Memória total, em GB, ou None quando não dá para saber."""
    if platform.system() == "Windows":
        class Estado(ctypes.Structure):
            _fields_ = [("tamanho", ctypes.c_ulong), ("uso", ctypes.c_ulong)] + [
                (nome, ctypes.c_ulonglong) for nome in ("total", "livre", "a", "b", "c", "d", "e")]
        estado = Estado()
        estado.tamanho = ctypes.sizeof(estado)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(estado)):
            return estado.total / GB
        return None
    try:
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / GB
    except (ValueError, OSError, AttributeError):
        return None


def java():
    """A versão do Java, ou o aviso de que não há nenhum."""
    try:
        saida = subprocess.run(["java", "-version"], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return "não encontrado"
    linhas = [linha for linha in (saida.stderr + saida.stdout).splitlines() if "version" in linha]
    return linhas[0].strip() if linhas else "não encontrado"


def porta_ocupada(porta, endereco="127.0.0.1"):
    """Tem alguém atendendo nesta porta?"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as tomada:
        tomada.settimeout(1)
        return tomada.connect_ex((endereco, porta)) == 0


def main():
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    total = memoria()
    disco = shutil.disk_usage(os.getcwd())
    print(f"Sistema:        {platform.system()} {platform.release()}, {platform.machine()}")
    print(f"Processadores:  {os.cpu_count()}")
    print("Memória total:  " + (f"{total:.1f} GB" if total else "veja no Gerenciador de Tarefas"))
    print(f"Disco livre:    {disco.free / GB:.0f} GB de {disco.total / GB:.0f} GB")
    print(f"Java:           {java()}")
    print(f"Porta {porta}:     {'ocupada' if porta_ocupada(porta) else 'livre'}")


if __name__ == "__main__":
    main()
