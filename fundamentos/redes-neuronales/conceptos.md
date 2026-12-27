# Redes neuronales: conceptos

Este documento explica con qué están hechos los modelos de IA y cómo aprenden. Se parte de la pieza más chica, la neurona artificial, y se llega a la idea de que un modelo de lenguaje enorme funciona con el mismo mecanismo que una red de juguete que aprende una regla de cuatro casos.

## 1. La idea en pocas palabras

Una **red neuronal** es una función formada por muchísimas operaciones muy simples (multiplicar, sumar, aplicar un filtro) encadenadas. Los números que usa por dentro se ajustan con ejemplos hasta que la función da buenas respuestas. Eso es todo. Su potencia no viene de que cada operación sea sofisticada, sino de la **cantidad** de operaciones y del **orden** en que se encadenan.

## 2. La neurona artificial

La pieza básica se llama neurona artificial, aunque su parecido con una neurona real es solo una inspiración. Hace tres cosas, siempre en este orden:

```text
  entradas        pesos
    x1 ──── × w1 ──┐
    x2 ──── × w2 ──┼──▶  SUMAR  ──▶ + sesgo ──▶  ACTIVACIÓN ──▶ salida
    x3 ──── × w3 ──┘
```

1. **Multiplica** cada entrada por un **peso**, que indica cuánta importancia se le da a esa entrada.
2. **Suma** todos los resultados y agrega un **sesgo**, un valor fijo que desplaza el total.
3. Pasa el resultado por una **función de activación**, un filtro que, como se verá en la sección 4, es indispensable.

En código, una neurona es esto:

```python
def neurona(entradas, pesos, sesgo):
    z = sum(x * w for x, w in zip(entradas, pesos)) + sesgo
    return max(0, z)          # activación ReLU: si es negativo, 0; si no, lo deja pasar
```

Una analogía ayuda a verla como lo que es, una pequeña decisión ponderada. Imaginá que decidís si salir a pasear. Las entradas son preguntas: ¿hace sol?, ¿tengo tiempo?, ¿queda lejos? Cada una pesa distinto: el sol importa mucho y la distancia poco. Sumás los motivos y, si el total supera cierto umbral, salís.

Los **pesos y los sesgos son los parámetros** del modelo. Aprender, para una red, significa encontrar buenos valores para ellos.

## 3. Capas: muchas neuronas en paralelo, una después de otra

Una neurona sola puede decidir muy poco. Por eso se las agrupa:

- Una **capa** es un conjunto de neuronas que miran las mismas entradas, cada una con pesos distintos, de modo que cada una detecta algo diferente.
- Una **red** apila capas, y la salida de una capa pasa a ser la entrada de la siguiente.

```text
 ENTRADA          CAPA OCULTA 1      CAPA OCULTA 2       SALIDA
  (datos)        (patrones simples)  (combinaciones)    (respuesta)

   ○ ──────────┬─▶ ○ ──────────────┬─▶ ○ ───────────┐
   ○ ──────────┼─▶ ○ ──────────────┼─▶ ○ ──────────┼─▶ ○
   ○ ──────────┼─▶ ○ ──────────────┼─▶ ○ ──────────┘
   ○ ──────────┴─▶ ○ ──────────────┴─▶ ○
        (cada flecha es un peso)
```

Se llaman "ocultas" las capas intermedias, porque no son ni la entrada ni la salida. Lo que ocurre en la práctica es que **las primeras capas detectan cosas simples y las siguientes las combinan en ideas más abstractas**. En una red que mira fotos, el recorrido va de bordes a formas, de formas a partes de objetos y de partes a objetos. En un modelo de lenguaje, va de relaciones entre letras y palabras a gramática, y de ahí a temas y razonamientos. Nadie programó esa jerarquía: aparece sola durante el entrenamiento.

## 4. Por qué hace falta la función de activación

Si la función de activación no existiera, apilar capas no serviría de nada. La razón es matemática: una suma ponderada de sumas ponderadas sigue siendo una sola suma ponderada, es decir, una función lineal. Una red de mil capas lineales equivale a una única capa.

La activación introduce una curvatura que rompe esa limitación y permite aprender relaciones complejas. Las más comunes son:

| Activación | Qué hace | Forma |
|---|---|---|
| **ReLU** | deja pasar los valores positivos y anula los negativos | `max(0, z)` |
| **Sigmoide** | comprime cualquier valor a uno entre 0 y 1 | curva en forma de S |
| **Softmax** | convierte varios puntajes en porcentajes que suman 100 % | se usa al final de un LLM (el tema *Muestreo* lo retoma) |

### La demostración clásica: el problema XOR

XOR significa "uno o el otro, pero no ambos". Esta es su tabla:

```text
entrada (0,0) → 0
entrada (0,1) → 1
entrada (1,0) → 1
entrada (1,1) → 0
```

Una sola neurona **no puede** resolverlo, porque los casos que dan 1 y los que dan 0 no se pueden separar trazando una línea recta. Con una capa oculta, en cambio, sí. El ejemplo ejecutable del tema lo muestra:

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

El error baja con las épocas (cada época es una pasada por todos los ejemplos) y al final las salidas se acercan a los valores esperados. Con solo **17 parámetros** la red aprendió algo que ninguna neurona sola podía. Lo que hizo la capa oculta fue **representar los datos de otra manera**, una en la que el problema se vuelve fácil. Esa es la idea de fondo de todo el aprendizaje profundo.

## 5. Cómo aprende: el ciclo de entrenamiento

El ciclo es el mismo que se describió en el tema *IA generativa*, ahora con más precisión. Se repite muchas veces:

```text
1. PASADA HACIA ADELANTE   dar un ejemplo y calcular la salida con los pesos actuales
2. MEDIR EL ERROR          comparar con la respuesta correcta (la "pérdida")
3. PASADA HACIA ATRÁS      calcular cuánto contribuyó cada peso al error
4. AJUSTAR                 mover cada peso un poquito en la dirección que baja el error
```

### Paso 3: la retropropagación

Una red real tiene millones de pesos. Para ajustarlos hay que saber **cuánto y en qué dirección** mover cada uno. La retropropagación (*backpropagation*) lo calcula de manera eficiente aplicando la regla de la cadena del cálculo, yendo desde la salida hacia atrás.

Una intuición: pensá en una fábrica con una línea de montaje donde el producto final salió defectuoso. Para repartir responsabilidades, recorrés la línea del final hacia el principio: el último puesto contribuyó con cierta cantidad de error, y el anterior influyó en el último en cierta medida, y así sucesivamente. Cada peso recibe una cuota de responsabilidad proporcional a cuánto influyó.

### Paso 4: el descenso del gradiente

El **gradiente** de un peso indica hacia dónde sube el error. Para bajarlo, el peso se mueve en el sentido contrario, con un paso chico:

```text
peso_nuevo = peso_viejo − tasa_de_aprendizaje × gradiente
```

La analogía clásica es bajar una montaña con niebla. No ves el valle, pero sentís la pendiente bajo los pies. Das un paso cuesta abajo, volvés a sentir la pendiente y repetís. La **tasa de aprendizaje** es el tamaño del paso: si es muy chico, tardás una eternidad; si es muy grande, te pasás de largo. El tema *Entrenamiento* lo retoma.

## 6. Por qué importan las GPU

Calcular una capa completa equivale a una **multiplicación de matrices**: la matriz de pesos por el vector de entradas. Esa operación se puede repartir en miles de cálculos independientes, y eso es justo lo que hacen bien las **GPU** (placas de video). Por eso el auge actual de la IA depende tanto de ese hardware. La matemática no es nueva (la retropropagación se popularizó en los años ochenta); lo nuevo es que ahora se puede hacer a gran escala.

## 7. Profundidad y capacidad

Más neuronas y más capas dan más capacidad para representar relaciones complejas. Pero más grande no siempre es mejor: una red demasiado grande para la cantidad de datos disponibles **memoriza** los ejemplos en lugar de aprender el patrón. Ese problema se llama *sobreajuste* y se explica en `problemas.md`.

También se demostró teóricamente que, con suficientes neuronas, una red puede aproximar prácticamente cualquier función. Pero que una red **pueda** hacerlo no significa que el entrenamiento la **encuentre** con los datos y el cómputo que realmente tenés.

## 8. Familias de redes

Las conexiones entre neuronas se organizan de maneras distintas según el tipo de dato:

| Tipo | Pensada para | Idea |
|---|---|---|
| **Perceptrón multicapa (MLP)** | datos tabulares y partes internas de redes mayores | capas completamente conectadas, como en el ejemplo del XOR |
| **Convolucional (CNN)** | imágenes | filtros pequeños que recorren la imagen buscando patrones locales |
| **Recurrente (RNN)** | secuencias como texto o audio | procesa en orden, con una "memoria" que pasa de un paso al siguiente |
| **Transformer** | texto y hoy casi todo lo demás | atención: cada elemento mira a todos los demás a la vez (el tema *Transformers* la explica) |

Los LLM actuales son redes neuronales con arquitectura transformer, de decenas de capas y miles de millones de pesos. Lo que viste con 17 parámetros es el mismo mecanismo, a otra escala.

## 9. De la red de juguete a un LLM

| | Red del XOR | LLM |
|---|---|---|
| Parámetros | 17 | miles de millones |
| Datos de entrenamiento | 4 ejemplos | billones de tokens de texto |
| Tarea | decir 0 o 1 | predecir el siguiente token |
| Capas | 1 oculta | decenas, con atención |
| Cómo aprende | descenso del gradiente | descenso del gradiente |
| Mecanismo | **el mismo** | **el mismo** |

## 10. Qué conviene recordar

1. Una neurona es una suma ponderada más una activación. Es simple a propósito.
2. Las capas apiladas construyen representaciones cada vez más abstractas.
3. La activación no lineal es lo que permite aprender algo más que rectas.
4. Aprender significa ajustar pesos para bajar el error, mediante retropropagación y descenso del gradiente.
5. Nadie programa lo que la red "sabe": sale de los ejemplos, y por eso es difícil de inspeccionar.

## Para seguir

El siguiente tema explica con qué unidades lee y escribe un modelo de lenguaje, los *tokens*. Después se ve cómo se representa el significado con números, y recién entonces se abre la red que más importa en este repositorio, el *LLM*.

## Ver también
- [LLM](../llm/README.md)
- [IA generativa](../ia-generativa/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Muestreo](../muestreo/README.md)
