"""Genera temperatura.png: barras agrupadas con los datos de ejemplos/muestreo.py."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

palabras = ["perro", "gato", "loro", "pez", "dragón", "escritorio"]
series = [
    ("Temperatura 0,3 (más decidido)", [79.0, 20.8, 0.1, 0.0, 0.0, 0.0], "#12355b"),
    ("Temperatura 1 (la original)",    [52.3, 35.0, 7.1, 4.3, 1.2, 0.1], "#c58b00"),
    ("Temperatura 2 (más parejo)",     [37.4, 30.6, 13.8, 10.7, 5.6, 1.9], "#2e7d4f"),
]
fig, ax = plt.subplots(figsize=(9, 4.6), dpi=200)
ancho = 0.26
for i, (nombre, vals, color) in enumerate(series):
    xs = [j + (i - 1) * ancho for j in range(len(palabras))]
    ax.bar(xs, vals, ancho, label=nombre, color=color)
ax.set_xticks(range(len(palabras)))
ax.set_xticklabels(palabras, fontsize=11)
ax.set_ylabel("Probabilidad (%)", fontsize=11)
ax.set_title("Qué probabilidad tiene cada palabra según la temperatura", fontsize=13, pad=12)
ax.legend(frameon=False, fontsize=10)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.yaxis.grid(True, color="#e3e7ec"); ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("temperatura.png")
