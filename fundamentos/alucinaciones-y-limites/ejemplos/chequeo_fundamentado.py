"""Chequeo de fundamentación (de juguete): ¿cada afirmación de una respuesta tiene respaldo en la fuente?

Mide cuántas palabras de contenido de cada oración aparecen en el texto fuente. Es una heurística
tosca: sirve para ver la IDEA de verificar contra una fuente, no para usar en producción.

Uso:  python3 chequeo_fundamentado.py
"""
import re

FUENTE = (
    "La garantía cubre defectos de fabricación durante 24 meses desde la compra. "
    "El servicio técnico atiende de lunes a viernes de 9 a 18 horas."
)

RESPUESTA = (
    "La garantía cubre defectos de fabricación durante 24 meses. "
    "El servicio técnico atiende también los sábados por la mañana. "
    "Los reembolsos se pagan en efectivo en la sucursal."
)

VACIAS = {"la", "el", "de", "los", "las", "a", "en", "por", "también", "desde", "se", "y", "durante"}


def contenido(oracion):
    return {w for w in re.findall(r"\w+", oracion.lower()) if w not in VACIAS}


fuente = contenido(FUENTE)
print(f"{'respaldo':>9}  oración")
for oracion in re.split(r"(?<=\.)\s+", RESPUESTA):
    palabras = contenido(oracion)
    apoyo = len(palabras & fuente) / len(palabras) if palabras else 0
    marca = "ok " if apoyo >= 0.8 else "REVISAR"
    print(f"{apoyo:>8.0%}  [{marca}] {oracion}")
print("\nLas oraciones con poco respaldo son candidatas a invento: hay que verificarlas a mano.")
