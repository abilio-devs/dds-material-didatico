"""Mostra o que passa e guarda no mensagens.txt. Uso: python escutar.py ["filtro"]. Pronto."""
import sys

from conexao import BROKER, CAMINHO, EQUIPE, PORTA, novo_cliente


def ao_conectar(cliente, dados, marcas, codigo, extras):
    print(f"{BROKER}: {codigo}. Assinando {filtro}", flush=True)
    cliente.subscribe(filtro, qos=1)      # aqui dentro, para assinar de novo se a conexão voltar


def ao_receber(cliente, arquivo, mensagem):
    quando = "guardada" if mensagem.retain else "nova"
    linha = f"{quando}\t{mensagem.topic}\t{mensagem.payload.decode(errors='replace')}"
    print(linha, flush=True)
    print(linha, file=arquivo, flush=True)


if __name__ == "__main__":
    filtro = sys.argv[1] if len(sys.argv) > 1 else f"escola/{EQUIPE}/#"
    with open("mensagens.txt", "a", encoding="utf-8") as saida:
        ouvinte = novo_cliente("escuta")
        ouvinte.user_data_set(saida)
        ouvinte.on_connect, ouvinte.on_message = ao_conectar, ao_receber
        ouvinte.connect(BROKER, PORTA)
        try:
            ouvinte.loop_forever()
        except KeyboardInterrupt:
            ouvinte.disconnect()
