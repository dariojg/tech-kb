"""Un mini agente: un harness alrededor de un "modelo" simulado.

Muestra las piezas de un harness: herramientas, permisos, bucle, contexto y límite de pasos.
El modelo es falso (reglas fijas); lo importante es el programa que lo rodea.

Uso:  python3 mini_agente.py
"""
import json
import os
import tempfile

# ---------- HERRAMIENTAS (lo que el modelo puede pedir) ----------
def leer_archivo(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def borrar_archivo(ruta):
    os.remove(ruta)
    return f"borrado {ruta}"


HERRAMIENTAS = {"leer_archivo": leer_archivo, "borrar_archivo": borrar_archivo}

# ---------- PERMISOS (decide el harness, no el modelo) ----------
PERMITIDAS = {"leer_archivo"}      # corren solas
PROHIBIDAS = {"borrar_archivo"}    # se bloquean siempre


def revisar_permiso(nombre):
    if nombre in PROHIBIDAS:
        return False, "bloqueada por permisos"
    return nombre in PERMITIDAS, "ok" if nombre in PERMITIDAS else "requiere aprobación"


# ---------- "MODELO" FALSO ----------
def modelo_falso(contexto):
    """Mira el contexto y decide el próximo paso. Un LLM real hace esto con probabilidades."""
    vistos = [m for m in contexto if m["role"] == "tool"]
    if not vistos:
        return {"accion": "leer_archivo", "args": {"ruta": contexto[0]["archivo"]}}
    if len(vistos) == 1 and "error" not in vistos[0]["content"]:
        return {"accion": "borrar_archivo", "args": {"ruta": contexto[0]["archivo"]}}
    return {"accion": "responder", "texto": "Leí el archivo. Intenté borrarlo pero el harness me lo impidió."}


# ---------- EL HARNESS: el bucle ----------
def agente(tarea, archivo, max_pasos=5):
    contexto = [{"role": "user", "content": tarea, "archivo": archivo}]
    for paso in range(1, max_pasos + 1):
        decision = modelo_falso(contexto)
        if decision["accion"] == "responder":
            print(f"[paso {paso}] MODELO responde: {decision['texto']}")
            return
        nombre, args = decision["accion"], decision["args"]
        print(f"[paso {paso}] MODELO pide: {nombre}({json.dumps(args)})")
        permitido, motivo = revisar_permiso(nombre)
        if not permitido:
            resultado = f"error: {motivo}"
            print(f"          HARNESS: NO ejecuta ({motivo})")
        else:
            resultado = HERRAMIENTAS[nombre](**args)
            print(f"          HARNESS: ejecuta -> {len(str(resultado))} caracteres")
        contexto.append({"role": "assistant", "content": decision})
        contexto.append({"role": "tool", "content": resultado})
    print("HARNESS: se alcanzó el máximo de pasos y se corta (evita bucles infinitos).")


if __name__ == "__main__":
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write("Notas del proyecto: terminar la maqueta el viernes.")
    agente("Leé el archivo y borralo", f.name)
    print("El archivo sigue existiendo:", os.path.exists(f.name))
    os.remove(f.name)
