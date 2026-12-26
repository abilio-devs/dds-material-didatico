"""Um broker de verdade, só para este computador. Pare com Ctrl+C. Pronto."""
import asyncio

from amqtt.broker import Broker

CONFIGURACAO = {
    "listeners": {"default": {"type": "tcp", "bind": "127.0.0.1:1883"}},
    "plugins": {"amqtt.plugins.authentication.AnonymousAuthPlugin": {"allow_anonymous": True}},
}


async def principal():
    broker = Broker(CONFIGURACAO)
    await broker.start()
    print("Broker em 127.0.0.1:1883. Ctrl+C para parar.", flush=True)
    await asyncio.Event().wait()


if __name__ == "__main__":
    try:
        asyncio.run(principal())
    except KeyboardInterrupt:
        print("Broker parado.")
