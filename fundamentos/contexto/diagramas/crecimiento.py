"""Genera crecimiento.png con los datos de ejemplos/simulador_contexto.py."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

turnos = [1, 2, 3, 4, 5]
enviados = [22, 51, 79, 104, 128]
fig, ax = plt.subplots(figsize=(8, 4.2), dpi=200)
barras = ax.bar(turnos, enviados, color="#12355b", width=0.6)
for b, v in zip(barras, enviados):
    ax.text(b.get_x() + b.get_width() / 2, v + 2, str(v), ha="center", fontsize=11)
ax.set_xticks(turnos)
ax.set_xticklabels([f"Turno {t}" for t in turnos], fontsize=11)
ax.set_ylabel("Tokens enviados en el turno", fontsize=11)
ax.set_title("Cada turno reenvía todo lo anterior, así que cada uno pesa más", fontsize=12.5, pad=12)
for lado in ("top", "right"):
    ax.spines[lado].set_visible(False)
ax.yaxis.grid(True, color="#e3e7ec"); ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("crecimiento.png")
