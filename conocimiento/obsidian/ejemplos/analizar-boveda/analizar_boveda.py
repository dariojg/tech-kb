"""Analiza una boveda de Obsidian: enlaces, retroenlaces, enlaces rotos y propiedades.

Una boveda es una carpeta de archivos Markdown: por eso un script (o un agente) la puede leer sin Obsidian.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

WIKILINK = re.compile(r"\[\[([^\]\|#^]+)(?:#[^\]\|]*)?(?:\|[^\]]*)?\]\]")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def leer_boveda(raiz: Path):
    notas = {}
    for p in sorted(raiz.rglob("*.md")):
        if ".obsidian" in p.parts:
            continue
        notas[p.relative_to(raiz).with_suffix("").as_posix()] = p.read_text(encoding="utf-8")
    return notas


def resolver(destino: str, notas: dict):
    """Un enlace puede escribirse con ruta ('clientes/Estudio Norte') o solo con el nombre ('Inicio')."""
    destino = destino.strip()
    if destino in notas:
        return destino
    coincidencias = [n for n in notas if n.split("/")[-1] == destino]
    return coincidencias[0] if len(coincidencias) == 1 else None


def propiedades(texto: str) -> dict:
    m = FRONTMATTER.match(texto)
    props = {}
    if m:
        for linea in m.group(1).splitlines():
            if ":" in linea:
                k, v = linea.split(":", 1)
                props[k.strip()] = v.strip()
    return props


def main(raiz: Path):
    notas = leer_boveda(raiz)
    salientes, retro, rotos = {}, defaultdict(set), []
    for nombre, texto in notas.items():
        cuerpo = FRONTMATTER.sub("", texto, count=1)
        destinos = set()
        for d in WIKILINK.findall(texto):           # incluye enlaces dentro de las propiedades
            real = resolver(d, notas)
            if real is None:
                rotos.append((nombre, d.strip()))
            else:
                destinos.add(real)
                retro[real].add(nombre)
        salientes[nombre] = destinos

    print(f"{len(notas)} notas")
    print("\nRetroenlaces (quien apunta a cada nota):")
    for n in sorted(notas):
        print(f"  {n:28} <- {sorted(retro[n])}")
    print("\nEnlaces rotos:", rotos)
    print("\nNotas sin ningun enlace entrante:", sorted(n for n in notas if not retro[n]))
    print("\nProyectos y su estado:")
    for n, t in notas.items():
        p = propiedades(t)
        if "proyecto" in p.get("tags", ""):
            print(f"  {n}: estado={p.get('estado')} cliente={p.get('cliente')}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "boveda-de-ejemplo")
