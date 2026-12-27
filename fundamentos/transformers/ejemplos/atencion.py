"""Autoatención (self-attention) de un solo "cabezal", con números chicos para poder leerla.

Los vectores están escritos a mano: [sujeto, verbo, objeto, animal]. En un transformer real,
los vectores Q, K y V salen de multiplicar los embeddings por matrices APRENDIDAS; acá se usan
los embeddings directamente para ver el mecanismo sin ruido.

Uso:  python3 atencion.py
"""
import math

TOKENS = ["el", "gato", "come", "pescado"]
EMB = {
    "el":      [0.1, 0.0, 0.0, 0.0],
    "gato":    [1.0, 0.0, 0.0, 1.0],
    "come":    [0.0, 1.0, 0.0, 0.0],
    "pescado": [0.0, 0.0, 1.0, 0.6],
}
X = [EMB[t] for t in TOKENS]
D = len(X[0])


def producto(a, b):
    return sum(x * y for x, y in zip(a, b))


def softmax(v):
    m = max(v)
    e = [math.exp(x - m) for x in v]
    s = sum(e)
    return [x / s for x in e]


def atencion(Q, K, V, causal=False):
    pesos, salidas = [], []
    for i, q in enumerate(Q):
        puntajes = [producto(q, k) / math.sqrt(D) for k in K]          # Q·Kᵀ / √d
        if causal:                                                      # no mirar al futuro
            puntajes = [p if j <= i else -1e9 for j, p in enumerate(puntajes)]
        w = softmax(puntajes)                                           # softmax
        salida = [sum(w[j] * V[j][c] for j in range(len(V))) for c in range(D)]  # mezcla de V
        pesos.append(w)
        salidas.append(salida)
    return pesos, salidas


def mostrar(pesos, titulo):
    print(f"\n{titulo}")
    print(" " * 10 + "".join(f"{t:>9}" for t in TOKENS))
    for t, fila in zip(TOKENS, pesos):
        print(f"{t:>9} " + "".join(f"{p:>9.2f}" for p in fila))


def posicional(pos, dim=4):
    """Codificación posicional sinusoidal (la del paper original)."""
    return [math.sin(pos / 10000 ** (i / dim)) if i % 2 == 0 else math.cos(pos / 10000 ** ((i - 1) / dim))
            for i in range(dim)]


pesos, salidas = atencion(X, X, X)
mostrar(pesos, "== 1. Pesos de atención (cada fila suma 1: a quién mira cada palabra) ==")
print("\nSalida de 'come' (mezcla de los valores de todas las palabras, según esos pesos):")
print("  ", [round(v, 2) for v in salidas[2]])

pesos_c, _ = atencion(X, X, X, causal=True)
mostrar(pesos_c, "== 2. Con máscara causal (como un LLM al generar: solo mira atrás) ==")
print("\nLa palabra 'el' solo puede mirarse a sí misma; 'pescado' puede mirar a todas las anteriores.")

# --- 4. Con una proyección de consulta (Wq): en un modelo real se APRENDE; acá la escribimos a mano ---
# Hace que un verbo "pregunte" por sujeto y objeto: su consulta pesa las dimensiones sujeto y objeto.
WQ = [
    [1, 0, 0, 0],   # sujeto
    [3, 0, 3, 0],   # verbo   -> su consulta busca sujeto y objeto
    [0, 0, 1, 0],   # objeto
    [0, 0, 0, 1],   # animal
]
Q = [[sum(x[i] * WQ[i][c] for i in range(D)) for c in range(D)] for x in X]
pesos_q, _ = atencion(Q, X, X)
mostrar(pesos_q, "== 3. Con una consulta aprendida (inventada a mano): 'come' busca sujeto y objeto ==")
print("\nAhora 'come' reparte su atención entre 'gato' (sujeto) y 'pescado' (objeto).")
print("Entrenar un transformer = encontrar estas matrices (Wq, Wk, Wv) para que la atención sea útil.")

print("\n== 4. Codificación posicional (el modelo necesita saber el ORDEN) ==")
for p in range(4):
    print(f"  posición {p}: {[round(v, 2) for v in posicional(p)]}")
print("  Sin esto, 'el gato come pescado' y 'pescado come gato el' serían la misma bolsa de palabras.")
