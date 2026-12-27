"""Genera descenso.png con la salida de ejemplos/descenso_gradiente.py."""
import subprocess, re, sys, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

aqui = pathlib.Path(__file__).resolve().parent
salida = subprocess.run([sys.executable, str(aqui.parent / "ejemplos" / "descenso_gradiente.py")],
                        capture_output=True, text=True, check=True).stdout
pasos, errores = [], []
for linea in salida.splitlines():
    m = re.match(r"\s*(\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+([\d.]+)\s*$", linea)
    if m:
        pasos.append(int(m.group(1))); errores.append(float(m.group(4)))
fig, ax = plt.subplots(figsize=(8, 4), dpi=200)
ax.plot(pasos, errores, marker="o", color="#12355b", linewidth=2)
ax.set_yscale("log")
ax.set_xlabel("Paso de entrenamiento", fontsize=11)
ax.set_ylabel("Error (escala logarítmica)", fontsize=11)
ax.set_title("El error baja a medida que se ajustan los parámetros", fontsize=12.5, pad=12)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.grid(True, color="#e3e7ec"); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig(aqui / "descenso.png")
print(list(zip(pasos, errores))[:4], "...", len(pasos), "puntos")
