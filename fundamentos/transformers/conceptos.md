# Transformers: conceptos

El transformer es la arquitectura de red neuronal que está detrás de casi todos los modelos de lenguaje actuales. Este documento explica qué problema resolvió, cómo funciona su pieza central (la atención), cómo se arma un modelo completo apilando esa pieza y qué costo tiene. Conviene haber leído antes el tema *LLM*, que presenta la idea general, y el de *Embeddings*, que explica cómo un token se convierte en una lista de números.

## 1. El problema que resolvieron

Hasta 2017, el texto se procesaba con **redes recurrentes** (RNN). Una red recurrente lee una palabra a la vez, en orden, y en cada paso pasa un resumen de lo leído hasta ese momento al paso siguiente. Eso tenía dos problemas serios:

1. **Era lento.** Cada paso necesita el resultado del anterior, así que no se puede repartir el trabajo entre muchos procesadores. Entrenar con grandes cantidades de texto llevaba muchísimo tiempo.
2. **Olvidaba.** La información de las palabras lejanas tenía que atravesar muchos pasos intermedios y se iba diluyendo. En un texto largo, el inicio llegaba al final muy desdibujado.

El **transformer** (Vaswani et al., 2017, en el trabajo *Attention Is All You Need*) eliminó la lectura en orden. Todas las palabras se procesan a la vez y cada una puede mirar directamente a cualquier otra, sin pasar por las del medio.

![Una red recurrente procesa las palabras en fila, una después de otra; un transformer las procesa todas a la vez y cada una puede mirar a cualquiera](diagramas/rnn-vs-transformer.png)

Esto resolvió los dos problemas juntos. Se puede entrenar en paralelo, aprovechando miles de procesadores gráficos, y no hay cuello de botella que haga olvidar lo lejano. Esa combinación fue lo que permitió escalar los modelos hasta el tamaño actual.

## 2. La autoatención, paso a paso

La pieza central del transformer es la **autoatención**. Para cada token del texto, calcula una versión enriquecida de ese mismo token, mezclando información de los demás según cuán relevantes le resulten. Se hace en cuatro pasos.

### Paso 1: tres vistas de cada token

Cada token llega representado por su embedding (la lista de números que explica el tema *Embeddings*). Ese embedding se multiplica por tres matrices distintas, que el modelo aprende durante el entrenamiento, y se obtienen tres vectores:

| Vector | Pregunta que representa | Analogía (buscar en una biblioteca) |
|---|---|---|
| **Q** (*query*, consulta) | ¿Qué estoy buscando? | Tu pedido de búsqueda |
| **K** (*key*, clave) | ¿De qué trato? | La etiqueta de cada libro |
| **V** (*value*, valor) | ¿Qué información aporto? | El contenido del libro |

Que haya tres vistas y no una sola tiene una razón. Lo que un token busca no tiene por qué coincidir con lo que ofrece, y separar "cómo me presento" (K) de "qué contenido entrego" (V) le da al modelo mucha más flexibilidad.

### Paso 2: puntuar quién es relevante para quién

Para cada token se compara su **Q** con la **K** de todos los tokens, mediante una operación llamada producto punto. Cuanto más se parecen la consulta y la clave, más alto es el puntaje. Un puntaje alto significa "este token me importa".

### Paso 3: convertir los puntajes en porcentajes

Los puntajes se dividen por `√d` (la raíz de la dimensión de los vectores), un factor que evita que los números crezcan demasiado. Después se aplica **softmax**, que los convierte en porcentajes que suman 100. El resultado es, para cada token, cuánta atención le presta a cada uno de los otros.

### Paso 4: mezclar

La salida de cada token es la suma de los **V** de todos los tokens, ponderada por esos porcentajes. Un token al que se le presta mucha atención aporta mucho de su contenido; uno al que se le presta poca aporta casi nada.

Los cuatro pasos juntos se escriben así:

```text
Atención(Q, K, V) = softmax( Q · Kᵀ / √d ) · V
```

### Verlo con números

El ejemplo del tema permite ver la atención calculada sobre una oración de cuatro palabras:

```bash
python3 ejemplos/atencion.py
```

En la tercera parte del ejemplo se arma a mano una consulta para que el verbo busque a su sujeto y a su objeto, y el resultado es este reparto de atención:

```text
                 el     gato     come  pescado
      come      0.10     0.40     0.09     0.40
```

La palabra "come" reparte su atención entre "gato" (quien come) y "pescado" (lo que se come), y casi no le presta a "el" ni a sí misma. **En un modelo real nadie escribe esas matrices.** Se aprenden entrenando al modelo para predecir texto, y terminan capturando relaciones como esta y muchísimas otras.

## 3. La máscara causal: no espiar el futuro

Los modelos que generan texto se entrenan para predecir el siguiente token. Si durante el entrenamiento cada token pudiera mirar a los que vienen después, estaría viendo la respuesta y no aprendería nada útil. Por eso se aplica una **máscara causal**: cada token solo puede mirar a sí mismo y a los anteriores.

Así queda el reparto de atención con la máscara, en la segunda parte del ejemplo (las celdas con 0 son las que la máscara tapa):

| | el | gato | come | pescado |
|---|---|---|---|---|
| **el** | 1.00 | 0 | 0 | 0 |
| **gato** | 0.28 | 0.72 | 0 | 0 |
| **come** | 0.27 | 0.27 | 0.45 | 0 |
| **pescado** | 0.19 | 0.25 | 0.19 | 0.37 |

Cada fila es un token y cada columna, a quién le presta atención. Se ve que la matriz queda triangular: ningún token mira hacia la derecha. Esta restricción es la que vuelve al modelo **autorregresivo**: genera de izquierda a derecha, y cada token nuevo solo "ve" lo que ya está escrito.

## 4. Varias cabezas: varias miradas a la vez

Una sola atención captura un único tipo de relación. Por eso un transformer hace **varias atenciones en paralelo**, llamadas **cabezas** (*heads*), cada una con sus propias matrices Q, K y V. Una cabeza puede fijarse en la concordancia gramatical, otra en a qué se refiere un pronombre, otra en el tema general, y otras en patrones que no tienen nombre humano.

Los resultados de todas las cabezas se unen (se concatenan) y se mezclan con una matriz más. Es como consultar a varios especialistas a la vez y combinar sus informes en uno solo.

## 5. El orden: la codificación posicional

Como todos los tokens se procesan a la vez, la atención por sí sola no sabe en qué orden están. Para ella, "el gato come pescado" y "pescado come gato el" serían la misma bolsa de palabras. Para resolverlo, a cada embedding se le **suma una señal de posición**. El trabajo original usó ondas senoidales, y hoy hay variantes más modernas (como las llamadas rotatorias), pero el propósito es el mismo: que el modelo sepa en qué lugar está cada token. La cuarta parte del ejemplo lo muestra.

## 6. El bloque transformer

Un transformer completo es **un mismo bloque repetido muchas veces**, en decenas de capas. Cada bloque tiene dos piezas, y cada una trabaja distinto:

![Un bloque transformer: autoatención, sumar y normalizar, red de avance, sumar y normalizar, con una conexión residual alrededor de cada pieza](diagramas/bloque-transformer.png)

- La **autoatención** es la parte de *comunicación*: los tokens intercambian información entre sí.
- La **red de avance** (MLP) es la parte de *cómputo*: una red neuronal, de las que explica el tema *Redes neuronales*, se aplica a cada token por separado. Se cree que ahí se guarda buena parte del conocimiento factual del modelo.
- La **conexión residual** es el atajo punteado del diagrama: la entrada de cada pieza se suma a su salida. Permite que la información fluya sin degradarse a través de muchas capas y facilita entrenar redes muy profundas.
- La **normalización** mantiene los números en un rango estable para que el entrenamiento no se desborde.

Una manera útil de pensarlo: en cada capa, cada token primero "habla" con los demás (atención) y después "piensa" por su cuenta (MLP). Repetido decenas de veces, la representación de cada token pasa de significar "esta palabra" a significar "esta palabra en este contexto, con todo su significado".

## 7. De los bloques a la predicción

Para llegar a una predicción, los bloques se rodean de una entrada y una salida:

![Recorrido completo: tokens, embeddings con posición, bloques transformer repetidos, vector final del último token, capa de salida, softmax y muestreo](diagramas/de-bloques-a-prediccion.png)

Se toma el vector final del último token, una capa de salida lo transforma en un puntaje por cada token del vocabulario, softmax convierte esos puntajes en probabilidades y el muestreo (el tema *Muestreo*) elige uno. Es el mismo recorrido que se vio en el tema *LLM*, visto desde adentro.

## 8. Variantes de arquitectura

No todos los transformers hacen lo mismo. Según hacia dónde puede mirar cada token, hay tres variantes:

| Tipo | Hacia dónde mira | Usos típicos | Ejemplos |
|---|---|---|---|
| **Solo decodificador** | Solo hacia atrás (con máscara causal) | Generar texto: los LLM actuales | La familia GPT, Claude, Llama |
| **Solo codificador** | Hacia ambos lados | Entender texto: clasificar, producir embeddings | BERT |
| **Codificador-decodificador** | El codificador lee todo; el decodificador genera | Traducción, resumen | T5 y el modelo original de 2017 |

Los modelos de lenguaje conversacionales actuales son, casi todos, de solo decodificador.

## 9. El costo de mirar todo contra todo

Como cada token mira a todos los anteriores, el trabajo de atención crece con el **cuadrado** de la longitud del texto. Si duplicás el contexto, ese cálculo se cuadruplica:

| Tokens | Pares a comparar |
|---|---|
| 1.000 | 1 millón |
| 2.000 | 4 millones |
| 4.000 | 16 millones |

Por eso las ventanas de contexto largas son caras, y hay mucha investigación en formas más eficientes de calcular la atención.

### La memoria de la generación: el KV cache

Al generar token por token, volver a calcular la atención de todo el texto anterior en cada paso sería un desperdicio, porque las K y las V de los tokens ya procesados no cambian. Por eso se las **guarda** (el *KV cache*) y en cada paso solo se calcula lo del token nuevo. Esto tiene ventajas y costos:

- Es más rápido, porque no se repite trabajo.
- Ocupa memoria de la GPU, y esa memoria crece con la longitud del contexto. Es una de las razones por las que los contextos largos y las muchas conversaciones simultáneas son costosos.
- La caché de prompts que ofrecen las APIs (el tema *Contexto* la explica) se apoya en esta misma idea.

## 10. Por qué escala, y por qué se impuso

Cuatro propiedades explican su éxito:

1. **Se paraleliza.** Durante el entrenamiento todos los tokens se procesan a la vez.
2. **Hay un camino directo entre cualquier par de tokens**, así que la distancia no produce olvido.
3. **Es simple y repetible.** El mismo bloque, apilado y ensanchado, mejora de forma bastante regular con más datos y más cómputo (el tema *Entrenamiento* lo desarrolla).
4. **Sirve para otros tipos de dato.** Si una imagen se convierte en parches (el tema *Multimodal*), un transformer también la procesa. Por eso hoy la misma arquitectura se usa para texto, imagen, audio y video.

## 11. Qué conviene recordar

1. La atención hace que cada token consulte a los demás y mezcle lo relevante (Q, K y V).
2. Un transformer es el mismo bloque (atención más MLP) repetido decenas de veces.
3. La máscara causal impide mirar el futuro y es lo que hace generativo al modelo.
4. La posición se agrega a mano, porque la atención no ve el orden.
5. Mirar todo contra todo es caro: el costo crece con el cuadrado de la longitud.
6. Las matrices Q, K y V no se programan: se aprenden.

## Para seguir

Ya sabés cómo se calculan las probabilidades del siguiente token. El tema *Muestreo* explica cómo se elige uno entre ellas.

## Ver también
- [Embeddings](../embeddings/README.md)
- [Redes neuronales](../redes-neuronales/README.md)
- [LLM](../llm/README.md)
- [Contexto](../contexto/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Multimodal](../multimodal/README.md)
- [Muestreo](../muestreo/README.md)
- [Tokens y tokenización](../tokens/README.md)
