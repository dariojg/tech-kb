"""Un tokenizador BPE (Byte Pair Encoding) de juguete.

Idea: empezar con letras sueltas y, en cada paso, fusionar el par de símbolos que más se repite
en un símbolo nuevo. Después de N fusiones queda un vocabulario de "pedazos de palabra".

Uso:  python3 bpe_juguete.py
"""
from collections import Counter

CORPUS = "bajo bajar bajada bajista alto altura altar alta bajo alto " * 3
FUSIONES = 12


def pares(secuencias):
    c = Counter()
    for seq, frec in secuencias.items():
        for a, b in zip(seq, seq[1:]):
            c[(a, b)] += frec
    return c


def fusionar(secuencias, par):
    nuevo = par[0] + par[1]
    resultado = {}
    for seq, frec in secuencias.items():
        out, i = [], 0
        while i < len(seq):
            if i < len(seq) - 1 and (seq[i], seq[i + 1]) == par:
                out.append(nuevo)
                i += 2
            else:
                out.append(seq[i])
                i += 1
        resultado[tuple(out)] = resultado.get(tuple(out), 0) + frec
    return resultado


def entrenar(texto, n):
    # cada palabra empieza como una tupla de caracteres, con "_" marcando el fin de palabra
    secuencias = Counter(tuple(p) + ("_",) for p in texto.split())
    secuencias = dict(secuencias)
    reglas = []
    for _ in range(n):
        cuenta = pares(secuencias)
        if not cuenta:
            break
        mejor = max(cuenta, key=cuenta.get)
        reglas.append(mejor)
        secuencias = fusionar(secuencias, mejor)
    return reglas


def tokenizar(palabra, reglas):
    seq = tuple(palabra) + ("_",)
    for par in reglas:  # se aplican en el mismo orden en que se aprendieron
        seq = tuple(fusionar({seq: 1}, par).keys())[0]
    return list(seq)


if __name__ == "__main__":
    reglas = entrenar(CORPUS, FUSIONES)
    print("== Fusiones aprendidas (en orden) ==")
    for i, (a, b) in enumerate(reglas, 1):
        print(f"  {i:>2}. '{a}' + '{b}' -> '{a + b}'")

    print("\n== Tokenizar palabras ==")
    for palabra in ["bajo", "bajada", "altura", "bajaste", "xyz"]:
        print(f"  {palabra:<8} -> {tokenizar(palabra, reglas)}")

    print("\nObservá: 'bajaste' no estaba en el corpus, pero se descompone en pedazos conocidos.")
    print("'xyz' no se parece a nada: queda en letras sueltas (más tokens por menos texto).")
