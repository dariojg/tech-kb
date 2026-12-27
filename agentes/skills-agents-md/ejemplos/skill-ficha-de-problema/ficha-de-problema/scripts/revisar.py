"""Revisa que una ficha de problema tenga las cuatro secciones con contenido."""
import sys
from pathlib import Path

SECCIONES = ["Que duele", "A quien", "Como se resuelve hoy", "Como sabria que mejoro"]


def revisar(texto: str) -> list[str]:
    faltas = []
    for nombre in SECCIONES:
        marca = f"## {nombre}"
        if marca not in texto:
            faltas.append(f"falta la seccion '{nombre}'")
            continue
        cuerpo = texto.split(marca, 1)[1].split("\n## ", 1)[0].strip()
        if not cuerpo:
            faltas.append(f"la seccion '{nombre}' esta vacia")
    return faltas


if __name__ == "__main__":
    faltas = revisar(Path(sys.argv[1]).read_text())
    if faltas:
        print("\n".join(faltas))
        sys.exit(1)
    print("ficha completa")
