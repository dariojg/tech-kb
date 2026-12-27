"""Servidor MCP de inventario: una herramienta, un recurso y un prompt."""
from typing import Annotated

from fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("Inventario")

STOCK = {"SILLA": 12, "MESA": 3, "LAMPARA": 0}


@mcp.tool
def stock(
    sku: Annotated[str, Field(description="Codigo del producto, ej. SILLA")],
) -> int:
    """Devuelve las unidades disponibles de un producto (0 si no existe)."""
    return STOCK.get(sku.upper(), 0)


@mcp.tool
def reponer(
    sku: Annotated[str, Field(description="Codigo del producto")],
    cantidad: Annotated[int, Field(description="Unidades a sumar", ge=1, le=1000)],
) -> dict:
    """Suma unidades al stock de un producto y devuelve el nuevo total."""
    clave = sku.upper()
    STOCK[clave] = STOCK.get(clave, 0) + cantidad
    return {"sku": clave, "stock": STOCK[clave]}


@mcp.resource("inventario://{sku}")
def ficha(sku: str) -> str:
    """Ficha de texto de un producto."""
    return f"{sku.upper()}: {STOCK.get(sku.upper(), 0)} unidades"


@mcp.prompt
def reporte(sku: str) -> str:
    """Pide un reporte breve de un producto."""
    return f"Consulta el stock de {sku} y redacta un reporte de dos lineas."


if __name__ == "__main__":
    import sys

    if "--http" in sys.argv:
        mcp.run(transport="http", host="127.0.0.1", port=8765)
    else:
        mcp.run()
