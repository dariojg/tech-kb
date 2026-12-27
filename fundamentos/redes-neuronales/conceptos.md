# Redes neuronales · Conceptos

## 1. La idea en una frase
Una **red neuronal** es una función hecha de muchísimas operaciones muy simples (multiplicar, sumar, aplicar un filtro) encadenadas, cuyos **números internos se ajustan con ejemplos** hasta que la función da buenas respuestas. Nada más. La potencia sale de la **cantidad** y del **orden** de esas operaciones simples.

## 2. La neurona artificial
Una neurona artificial hace tres cosas:

```text
  entradas        pesos
    x1 ──── × w1 ──┐
    x2 ──── × w2 ──┼──▶  SUMAR  ──▶ + sesgo ──▶  ACTIVACIÓN ──▶ salida
    x3 ──── × w3 ──┘
```
1. **Multiplica** cada entrada por un **peso** (cuánta importancia le da).
2. **Suma** todo y agrega un **sesgo** (un empujón fijo).
3. Pasa el resultado por una **función de activación** (un filtro no lineal).

En código, es esto:
```python
def neurona(entradas, pesos, sesgo):
    z = sum(x * w for x, w in zip(entradas, pesos)) + sesgo
    return max(0, z)          # activación ReLU: si es negativo, 0; si no, lo deja pasar
```
Analogía: **decidir si salir a pasear.** Entradas: ¿hace sol? ¿tengo tiempo? ¿está lejos? Cada una pesa distinto (el sol importa mucho, la distancia poco). Sumás los motivos, y si el total pasa cierto umbral, salís. Una neurona es una mini-decisión ponderada.

**Los pesos y sesgos son los parámetros.** Aprender = encontrar buenos valores para ellos.

## 3. Capas: muchas neuronas en paralelo, apiladas
- Una **capa** es un grupo de neuronas que miran las **mismas entradas** pero con pesos distintos (cada una detecta algo diferente).
- Una **red** apila capas: la salida de una capa es la entrada de la siguiente.

```text
 ENTRADA          CAPA OCULTA 1      CAPA OCULTA 2       SALIDA
  (datos)        (patrones simples)  (combinaciones)    (respuesta)

   ○ ──────────┬─▶ ○ ──────────────┬─▶ ○ ───────────┐
   ○ ──────────┼─▶ ○ ──────────────┼─▶ ○ ──────────┼─▶ ○
   ○ ──────────┼─▶ ○ ──────────────┼─▶ ○ ──────────┘
   ○ ──────────┴─▶ ○ ──────────────┴─▶ ○
        (cada flecha es un peso)
```
Lo que ocurre en la práctica: **las primeras capas detectan cosas simples y las siguientes las combinan en ideas más abstractas.** En una red que mira fotos: bordes → formas → partes de objetos → objetos. En un modelo de lenguaje: relaciones entre letras y palabras → gramática → temas y razonamientos. Nadie programó esa jerarquía: **aparece sola** al entrenar.

## 4. Por qué hace falta la función de activación

Si no existiera, apilar capas **no serviría de nada**: la suma de sumas ponderadas sigue siendo una sola suma ponderada (una función lineal). Una red de mil capas lineales es equivalente a una sola capa.

La activación introduce una **curvatura** que permite aprender relaciones complejas. Las más comunes:

| Activación | Qué hace | Forma |
|---|---|---|
| **ReLU** | deja pasar lo positivo, anula lo negativo | `max(0, z)` |
| **Sigmoide** | comprime a un valor entre 0 y 1 | curva en S |
| **Softmax** | convierte varios puntajes en porcentajes que suman 100 % | se usa al final de un LLM (ver el tema *Muestreo*) |

### La demostración clásica: XOR
XOR significa "uno u otro, pero no ambos":

```text
entrada (0,0) → 0
entrada (0,1) → 1
entrada (1,0) → 1
entrada (1,1) → 0
```
Una sola neurona **no puede** resolverlo, porque los casos que dan 1 y los que dan 0 no se pueden separar con una línea recta. Con **una capa oculta** sí. El ejemplo ejecutable lo muestra:

```bash
python3 ejemplos/red_xor.py
```
```text
  época     0: error = 0.3173
  época  1000: error = 0.0215
  época  4000: error = 0.0010

  entrada [0, 0] -> salida 0.021   (esperado 0)
  entrada [0, 1] -> salida 0.966   (esperado 1)
  entrada [1, 0] -> salida 0.970   (esperado 1)
  entrada [1, 1] -> salida 0.039   (esperado 0)
```
Con **17 parámetros** la red aprendió algo que ninguna neurona sola podía. La capa oculta aprende a **representar los datos de otra forma** en la que el problema se vuelve fácil. Esa es la idea de fondo de todo el aprendizaje profundo.

## 5. Cómo aprende: el ciclo de entrenamiento

Es el mismo ciclo que viste en el tema *IA generativa*, ahora con precisión:

```text
repetir muchas veces:
  1. PASADA HACIA ADELANTE   dar un ejemplo y calcular la salida con los pesos actuales
  2. MEDIR EL ERROR          comparar con la respuesta correcta (la "pérdida")
  3. PASADA HACIA ATRÁS      calcular cuánto contribuyó cada peso al error
  4. AJUSTAR                 mover cada peso un poquito en la dirección que baja el error
```

### El paso 3: retropropagación (backpropagation)
Hay millones de pesos. ¿Cómo saber **cuánto y hacia dónde** mover cada uno? La retropropagación lo calcula **eficientemente** aplicando la **regla de la cadena** del cálculo, yendo **desde la salida hacia atrás**.

Intuición: pensá en una fábrica con una cadena de montaje donde el producto final salió defectuoso. Para repartir responsabilidades vas **del final hacia el principio**: "el último puesto contribuyó tanto, y el anterior influyó en el último tanto…". Cada peso recibe una cuota de culpa proporcional a cuánto influyó.

### El paso 4: descenso del gradiente
El **gradiente** de un peso indica **hacia dónde sube el error**. Para bajar el error, se mueve el peso en sentido **contrario**, un paso chico:

```text
peso_nuevo = peso_viejo − tasa_de_aprendizaje × gradiente
```
Analogía: **bajar una montaña con niebla.** No ves el valle, pero sentís la pendiente bajo los pies. Das un paso cuesta abajo, volvés a sentir, y repetís. La **tasa de aprendizaje** es el tamaño del paso: muy chico y tardás eternidades; muy grande y te pasás de largo (se ve en el tema *Entrenamiento*).

## 6. Todo es multiplicación de matrices (y por eso las GPU)
Calcular una capa entera es **una multiplicación de matrices**: la matriz de pesos por el vector de entradas. Esa operación se puede repartir en miles de cálculos independientes, que es justo lo que hacen bien las **GPU** (tarjetas gráficas). Por eso el auge de la IA depende tanto de ese hardware: no porque la matemática sea nueva (la retropropagación data de los años 80), sino porque **ahora se puede hacer a escala**.

## 7. Profundidad y capacidad
- **Más neuronas y más capas = más capacidad** para representar relaciones complejas.
- **Sin límite no es mejor:** una red demasiado grande para pocos datos **memoriza** los ejemplos en vez de aprender el patrón (*sobreajuste*, ver `problemas.md`).
- Se demostró teóricamente que, con suficientes neuronas, una red puede aproximar prácticamente cualquier función. Pero que **pueda** no significa que el entrenamiento **la encuentre** con los datos y el cómputo que tenés.

## 8. Familias de redes
La estructura de las conexiones se adapta al tipo de dato:

| Tipo | Pensada para | Idea |
|---|---|---|
| **Perceptrón multicapa (MLP)** | datos tabulares, partes internas de redes mayores | capas completamente conectadas, como el ejemplo |
| **Convolucional (CNN)** | imágenes | filtros pequeños que recorren la imagen buscando patrones locales |
| **Recurrente (RNN)** | secuencias (texto, audio) | procesa en orden, con una "memoria" que se pasa al siguiente paso |
| **Transformer** | texto, y hoy casi todo | atención: cada elemento mira a todos los demás a la vez (ver el tema *LLM*) |

Los LLM actuales son **redes neuronales con arquitectura transformer**, de decenas de capas y miles de millones de pesos. Lo que viste con 17 parámetros es el mismo mecanismo.

## 9. De la red de juguete a un LLM

| | Red XOR | LLM |
|---|---|---|
| Parámetros | 17 | miles de millones |
| Datos de entrenamiento | 4 ejemplos | billones de tokens de texto |
| Tarea | decir 0 o 1 | predecir el siguiente token |
| Capas | 1 oculta | decenas, con atención |
| Entrenamiento | descenso del gradiente | descenso del gradiente |
| Mecanismo | **el mismo** | **el mismo** |

## 10. Lo que tenés que recordar
1. **Neurona = suma ponderada + activación.** Es simple a propósito.
2. **Capas apiladas** construyen representaciones cada vez más abstractas.
3. **La activación no lineal** es lo que permite aprender algo más que rectas.
4. **Aprender = ajustar pesos** para bajar el error, usando retropropagación y descenso del gradiente.
5. **Nadie programa lo que la red "sabe":** sale de los ejemplos, y por eso es difícil de inspeccionar.

## Para seguir
Ahora que sabés qué es una red, el siguiente tema abre la que más importa: *LLM*, una red neuronal transformer que predice texto.

## Ver también
- [Muestreo](../muestreo/README.md)
- [IA generativa](../ia-generativa/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [LLM](../llm/README.md)
