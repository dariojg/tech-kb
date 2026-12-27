"""Prueba el servidor: en memoria, o por HTTP si se pasa una URL."""
import asyncio
import sys

from fastmcp import Client

import servidor


async def main():
    destino = sys.argv[1] if len(sys.argv) > 1 else servidor.mcp
    async with Client(destino) as c:
        print("herramientas:", [t.name for t in await c.list_tools()])
        esquema = (await c.list_tools())[1].input_schema
        print("esquema de reponer:", esquema["properties"])
        print("stock SILLA:", (await c.call_tool("stock", {"sku": "silla"})).data)
        print("reponer:", (await c.call_tool("reponer", {"sku": "mesa", "cantidad": 5})).data)
        print("recurso:", (await c.read_resource("inventario://lampara"))[0].text)
        try:
            await c.call_tool("reponer", {"sku": "mesa", "cantidad": 0})
        except Exception as e:
            print("cantidad=0 rechazada:", type(e).__name__)


asyncio.run(main())
