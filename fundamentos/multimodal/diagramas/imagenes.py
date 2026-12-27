"""Genera parches.png y ruido.png a partir de la imagen de ejemplos/imagen_como_numeros.py."""
import contextlib, io, pathlib, random, runpy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

aqui = pathlib.Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(aqui.parent / "ejemplos" / "imagen_como_numeros.py"))
G = ns["GRILLA"]; n = len(G)

# 1) La imagen como grilla de números, cortada en parches de 4x4
fig, ax = plt.subplots(figsize=(5.4, 5.4), dpi=200)
ax.imshow(G, cmap="gray", vmin=0, vmax=1)
for i in range(n):
    for j in range(n):
        ax.text(j, i, f"{G[i][j]:.0f}", ha="center", va="center", fontsize=7,
                color="#c9d1d9" if G[i][j] < 0.5 else "#44546a")
for k in range(0, n + 1, 4):
    ax.axhline(k - 0.5, color="#c58b00", linewidth=2.2)
    ax.axvline(k - 0.5, color="#c58b00", linewidth=2.2)
ax.set_xticks([]); ax.set_yticks([])
ax.set_title("Imagen de 12×12 = 144 números, cortada en 9 parches de 4×4", fontsize=10.5, pad=10)
fig.tight_layout(); fig.savefig(aqui / "parches.png"); plt.close(fig)

# 2) Difusión hacia adelante: la imagen se va llenando de ruido
rng = random.Random(3)
niveles = [0.0, 0.5, 0.85, 1.0]
fig, axs = plt.subplots(1, 4, figsize=(10, 2.9), dpi=200)
for ax, t in zip(axs, niveles):
    ruidosa = [[(1 - t) * v + t * rng.random() for v in fila] for fila in G]
    ax.imshow(ruidosa, cmap="gray", vmin=0, vmax=1)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"Ruido {t:.0%}", fontsize=11)
fig.suptitle("Difusión hacia adelante: de la imagen al ruido puro (generar es el camino inverso)", fontsize=11.5, y=1.02)
fig.tight_layout(); fig.savefig(aqui / "ruido.png", bbox_inches="tight")
