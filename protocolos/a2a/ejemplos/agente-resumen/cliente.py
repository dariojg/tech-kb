"""Descubre el agente por su Agent Card y le manda un mensaje."""
import asyncio

import httpx

from a2a.client import A2ACardResolver, ClientConfig, create_client
from a2a.helpers import get_message_text, new_text_message
from a2a.types import Role, SendMessageRequest

BASE = "http://127.0.0.1:9999"


async def main():
    async with httpx.AsyncClient() as http:
        tarjeta = await A2ACardResolver(httpx_client=http, base_url=BASE).get_agent_card()
        print("agente:", tarjeta.name, "| habilidades:", [s.id for s in tarjeta.skills])

        cliente = await create_client(agent=tarjeta, client_config=ClientConfig(streaming=False))
        pedido = SendMessageRequest(
            message=new_text_message("Hola mundo. Esto es una prueba de A2A.", role=Role.ROLE_USER)
        )
        async for respuesta in cliente.send_message(pedido):
            print(respuesta)


asyncio.run(main())
