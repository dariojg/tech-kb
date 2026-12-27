"""Entrenar = ajustar parámetros para que el error baje. Versión mínima: una recta.

El "modelo" es y = w*x + b. Los datos siguen y = 2*x + 1 (con un poco de ruido). Empezamos con
w y b malos y los vamos corrigiendo viendo cuánto nos equivocamos. Es el mismo principio con que
se entrena un LLM, pero con 2 parámetros en lugar de miles de millones.

Uso:  python3 descenso_gradiente.py
"""
import random

rng = random.Random(0)
DATOS = [(x, 2 * x + 1 + rng.uniform(-0.3, 0.3)) for x in range(-5, 6)]


def perdida(w, b):
    """Error cuadrático medio: promedio de (predicción - real)^2."""
    return sum((w * x + b - y) ** 2 for x, y in DATOS) / len(DATOS)


def entrenar(tasa, pasos):
    w, b = 0.0, 0.0  # parámetros iniciales: cualquier cosa
    historia = []
    for paso in range(pasos + 1):
        historia.append((paso, w, b, perdida(w, b)))
        # gradiente: hacia dónde SUBE el error; vamos en sentido contrario
        gw = sum(2 * (w * x + b - y) * x for x, y in DATOS) / len(DATOS)
        gb = sum(2 * (w * x + b - y) for x, y in DATOS) / len(DATOS)
        w -= tasa * gw
        b -= tasa * gb
    return historia


print("== Entrenamiento con tasa de aprendizaje 0.02 ==")
print(f"{'paso':>5}{'w':>9}{'b':>9}{'error':>10}")
for paso, w, b, p in entrenar(0.02, 100)[::20]:
    print(f"{paso:>5}{w:>9.3f}{b:>9.3f}{p:>10.4f}")
print("  (el 'conocimiento' final está en w ≈ 2 y b ≈ 1)")

print("\n== Qué pasa si la tasa es demasiado grande (0.2) ==")
for paso, w, b, p in entrenar(0.2, 6):
    print(f"  paso {paso}: error = {p:.3g}")
print("  El error EXPLOTA: cada corrección se pasa de largo. Por eso la tasa de aprendizaje importa.")
