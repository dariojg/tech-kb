# Transformers · Conceptos

## 1. El problema que resolvieron
Antes de 2017, el texto se procesaba con **redes recurrentes** (RNN): leían **una palabra a la vez, en orden**, pasando un resumen al paso siguiente.

```text
  el → gato → come → pescado → …
   └───▶ └───▶ └───▶ └───▶      cada paso depende del anterior
```
Dos problemas graves:
1. **Lentitud:** como cada paso espera al anterior, no se puede paralelizar. Entrenar con mucho texto era lentísimo.
2. **Olvido:** la información de palabras lejanas se iba diluyendo al pasar por muchos pasos.

El **transformer** (Vaswani et al., 2017, *Attention Is All You Need*) eliminó la lectura en orden: **todas las palabras se procesan a la vez y cada una puede mirar directamente a cualquier otra.** Se entrena en paralelo (así se aprovechan las GPU) y no hay "cuello de botella" que olvide lo lejano. Eso permitió escalar.

## 2. Autoatención, paso a paso

Para cada token del texto, la autoatención calcula **una versión enriquecida de sí mismo**, mezclando información de los demás según relevancia.

### Paso 1: tres vistas de cada token
A cada token (representado por su embedding, *Embeddings*) se lo multiplica por **tres matrices aprendidas** y se obtienen tres vectores:

| Vector | Pregunta que representa | Analogía (búsqueda en una biblioteca) |
|---|---|---|
| **Q** (*query*, consulta) | "¿qué estoy buscando?" | tu pedido de búsqueda |
| **K** (*key*, clave) | "¿de qué trato?" | la etiqueta en cada libro |
| **V** (*value*, valor) | "¿qué información aporto?" | el contenido del libro |

### Paso 2: puntuar quién es relevante para quién
Para cada token, se compara su **Q** con la **K de todos los tokens** (producto punto). Un resultado alto significa "esto me importa".

### Paso 3: convertir a porcentajes
Se divide por `√d` (para que los números no crezcan demasiado) y se aplica **softmax**: queda una distribución que suma 100 % de "cuánta atención le presto a cada token".

### Paso 4: mezclar
La salida del token es la **suma de los V de todos, ponderada por esos porcentajes**.

```text
Atención(Q, K, V) = softmax( Q · Kᵀ / √d ) · V
```

### Verlo con números
```bash
python3 ejemplos/atencion.py
```
La parte 3 del ejemplo usa una consulta armada a mano para que el verbo busque a su sujeto y a su objeto:
```text
                 el     gato     come  pescado
      come      0.10     0.40     0.09     0.40
```
"come" reparte su atención entre "gato" (quien come) y "pescado" (lo que se come). **En un modelo real nadie escribe estas matrices:** se aprenden entrenando para predecir texto, y terminan capturando relaciones como esta y muchas otras.

## 3. La máscara causal: no espiar el futuro
Los LLM que generan texto se entrenan para **predecir el siguiente token**. Si durante el entrenamiento cada token pudiera mirar a los que vienen después, **haría trampa** (vería la respuesta). Por eso se aplica una **máscara causal**: cada token solo puede mirar a **sí mismo y a los anteriores**.

```text
                 el     gato     come  pescado
         el     1.00     0       0       0
       gato     0.28     0.72    0       0
       come     0.27     0.27    0.45    0
    pescado     0.19     0.25    0.19    0.37
```
(Esa es la parte 2 del ejemplo.) Es lo que hace al modelo **autorregresivo**: genera de izquierda a derecha, y cada token nuevo solo "ve" lo anterior.

## 4. Múltiples cabezas: varias miradas a la vez
Una sola atención captura **un tipo de relación**. Un transformer hace **varias atenciones en paralelo** (**cabezas**, *heads*), cada una con sus propias matrices Q, K y V:
- una cabeza puede fijarse en la **concordancia gramatical**,
- otra en **a qué se refiere un pronombre**,
- otra en **el tema general**,
- otras en patrones que no tienen nombre humano.

Los resultados de todas las cabezas se **concatenan** y se mezclan con otra matriz. Es como consultar a varios especialistas a la vez y combinar sus informes.

## 5. El orden: codificación posicional
Como todos los tokens se procesan a la vez, **la atención por sí sola no sabe el orden**: "el gato come pescado" y "pescado come gato el" serían la misma bolsa de palabras. Para resolverlo, a cada embedding se le **suma una señal de posición**. El paper original usó ondas senoidales; hoy hay variantes más modernas (como las rotatorias), pero el propósito es el mismo: **que el modelo sepa en qué lugar está cada token.** (Parte 4 del ejemplo.)

## 6. El bloque transformer
Un transformer es **un mismo bloque repetido muchas veces** (decenas de capas). Cada bloque tiene dos piezas:

```text
        entrada del bloque
              │
              ├────────────────┐
              ▼                │
   1. AUTOATENCIÓN             │   (los tokens intercambian información)
              │                │
              ▼                │
        sumar y normalizar ◀───┘   ← conexión residual
              │
              ├────────────────┐
              ▼                │
   2. RED DE AVANCE (MLP)      │   (cada token se procesa por separado)
              │                │
              ▼                │
        sumar y normalizar ◀───┘   ← conexión residual
              │
              ▼
        salida del bloque  →  entra al siguiente bloque
```

- **Autoatención:** *comunicación* entre tokens (cada uno mira a los otros).
- **Red de avance (MLP):** *cómputo* individual: una red neuronal (*Redes neuronales*) aplicada a cada token. Se cree que ahí se almacena buena parte del conocimiento factual.
- **Conexión residual:** la entrada del bloque se **suma** a su salida. Permite que la información fluya sin degradarse a través de muchas capas y facilita el entrenamiento de redes profundas.
- **Normalización:** mantiene los números en un rango estable.

Idea útil: en cada capa, cada token "habla" con los demás (atención) y después "piensa" por su cuenta (MLP). Repetido decenas de veces, su representación pasa de "esta palabra" a "esta palabra en este contexto, con su significado completo".

## 7. De los bloques a la predicción de palabras
```text
tokens → embeddings + posición → [bloque × N] → vector final del último token
       → capa de salida (un puntaje por cada token del vocabulario)
       → softmax → probabilidades → muestreo (../muestreo/)
```
Es exactamente el recorrido de *LLM* visto desde adentro.

## 8. Variantes de arquitectura

| Tipo | Mira | Usos típicos | Ejemplo |
|---|---|---|---|
| **Solo decodificador** | solo hacia atrás (máscara causal) | **generar texto** — los LLM actuales | familia GPT, Claude, Llama |
| **Solo codificador** | hacia ambos lados | **entender** texto: clasificar, embeddings | BERT |
| **Codificador-decodificador** | el codificador lee todo; el decodificador genera | traducción, resumen | T5 y el modelo original de 2017 |

Los modelos de lenguaje conversacionales actuales son, casi todos, **solo decodificador**.

## 9. Costos: el precio de mirar todo contra todo
Cada token mira a todos los anteriores, así que el trabajo de atención crece con el **cuadrado** de la longitud del texto: duplicar el contexto cuadruplica ese cálculo.

```text
tokens:        1.000        2.000        4.000
pares a comparar: 1 M   →    4 M    →    16 M     (×4 cada vez que se duplica)
```
Por eso las ventanas de contexto largas son caras y hay mucha investigación en atención más eficiente.

### La memoria de la generación: KV cache
Al generar token por token, recalcular la atención de todo el texto anterior en cada paso sería un desperdicio. Se **guardan las K y V ya calculadas** de los tokens previos (*KV cache*) y en cada paso solo se calcula lo del token nuevo. Ventajas y costos:
- **Más rápido**, porque no se repite trabajo.
- **Ocupa memoria de la GPU** que crece con la longitud del contexto, y es una de las razones por las que los contextos largos y muchas conversaciones simultáneas son costosos.
- La **caché de prompts** de las APIs (*Contexto*) se apoya en esta misma idea.

## 10. Por qué escala (y por qué mandó)
1. **Paralelizable:** todos los tokens se procesan a la vez durante el entrenamiento.
2. **Camino directo entre cualquier par de tokens:** sin olvido por distancia.
3. **Simple y repetible:** el mismo bloque, apilado y ensanchado, mejora de forma bastante regular con más datos y cómputo (*Entrenamiento*).
4. **Sirve para otros datos:** si convertís una imagen en parches (*Multimodal*), un transformer también la procesa. Por eso hoy lo mismo se usa en texto, imagen, audio y video.

## 11. Lo que tenés que recordar
1. **Atención = cada token consulta a los demás y mezcla lo relevante** (Q, K, V).
2. **Un transformer = el mismo bloque (atención + MLP) repetido decenas de veces.**
3. **La máscara causal** impide mirar el futuro y hace al modelo generativo.
4. **La posición se agrega a mano** porque la atención no ve el orden.
5. **Mirar todo contra todo es caro:** cuadrático en la longitud.
6. **Las matrices Q, K, V no se programan: se aprenden.**

## Para seguir
*Tokens y tokenización*: cómo se parte el texto antes de entrar a esta arquitectura.

## Ver también
- [Embeddings](../embeddings/README.md)
- [Redes neuronales](../redes-neuronales/README.md)
- [LLM](../llm/README.md)
- [Contexto](../contexto/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Multimodal](../multimodal/README.md)
- [Tokens y tokenización](../tokens/README.md)
