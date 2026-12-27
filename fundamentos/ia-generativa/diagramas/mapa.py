"""Genera mapa.png: cajas anidadas de la IA, de lo más amplio a lo más específico."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

niveles = [
    ("Inteligencia artificial", "sistemas que hacen tareas que requerirían inteligencia humana", "#eef1f4"),
    ("Aprendizaje automático", "el sistema aprende las reglas a partir de ejemplos", "#e8f0fb"),
    ("Aprendizaje profundo", "redes neuronales de muchas capas", "#dce8f8"),
    ("IA generativa", "modelos que producen contenido nuevo: texto, imagen, audio", "#fff4d6"),
    ("LLM", "modelo de lenguaje grande: IA generativa para texto", "#ffe7a8"),
]
fig, ax = plt.subplots(figsize=(9, 6.6), dpi=200)
ax.set_xlim(0, 100); ax.set_ylim(0, 74); ax.axis("off")
izq, der, sup, inf = 1.0, 99.0, 73.0, 1.0
for i, (titulo, sub, color) in enumerate(niveles):
    ax.add_patch(FancyBboxPatch((izq, inf), der - izq, sup - inf,
                                boxstyle="round,pad=0,rounding_size=2.2",
                                facecolor=color, edgecolor="#12355b", linewidth=1.5))
    ax.text(50, sup - 2.6, titulo, ha="center", va="center", fontsize=13, fontweight="bold", color="#12202e")
    ax.text(50, sup - 6.0, sub, ha="center", va="center", fontsize=9, color="#44546a")
    izq, der, sup, inf = izq + 4.5, der - 4.5, sup - 9.5, inf + 2.0
fig.tight_layout(pad=0.3); fig.savefig("mapa.png")
