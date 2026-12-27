# LLM: conceptos

> Antes de leer esto conviene tener una idea de qué es una red neuronal, porque un LLM es una. Allí se explican los "parámetros" y el "entrenamiento", dos palabras que acá usamos todo el tiempo.

Cuando le escribís a un asistente de IA y la respuesta empieza a aparecer palabra por palabra, parece que alguien del otro lado estuviera pensando y escribiendo. Lo que ocurre en realidad es más simple y más extraño a la vez. Este documento lo explica desde cero: qué hace un modelo de lenguaje grande (LLM, por *Large Language Model*), cómo llega a una respuesta, de dónde sale lo que sabe y por qué eso explica tanto sus virtudes como sus errores.

## 1. Qué hace un LLM: adivinar lo que sigue

Un LLM hace una sola cosa. Recibe un texto y calcula **qué fragmento de texto es más probable que venga a continuación**. A esos fragmentos se los llama *tokens* (cada uno es más o menos una palabra, o un pedazo de palabra; el tema *Tokens y tokenización* los explica en detalle). Todo lo que parece distinto, como responder una pregunta, resumir un informe o escribir un programa, sale de repetir esa misma operación muchas veces.

Pensá en el autocompletado del teléfono, que sugiere la palabra siguiente mientras escribís. Un LLM funciona con la misma idea, pero con una diferencia enorme de escala: en lugar de mirar las últimas dos palabras, mira todo el texto que tiene delante, y en lugar de una regla simple usa una red neuronal con miles de millones de números ajustados durante el entrenamiento.

Veamos qué pasa con un texto corto:

```text
Texto recibido:  "La capital de Francia es"

El modelo calcula una probabilidad para cada token que podría seguir:

   " París"   →  92 %
   " una"     →   2 %
   " Lyon"    →   1 %
   " la"      → 0,8 %
   … miles de opciones más, cada una con una probabilidad diminuta …
```

Fijate en un detalle que cambia cómo se entiende todo lo demás: **el modelo no devuelve "la respuesta"**. Devuelve una lista de probabilidades, una por cada token que conoce. Que finalmente aparezca " París" depende de un paso posterior que elige uno de esos candidatos. A ese paso se lo llama *muestreo* y se explica en el tema *Muestreo*. Por ahora alcanza con saber que existe y que a veces elige el más probable y a veces no.

## 2. Cómo se arma una respuesta larga

Una probabilidad para el próximo token sirve para completar una palabra, pero una respuesta tiene muchas. Para producirla, el modelo repite el mismo procedimiento una y otra vez. Cada vez que elige un token, lo agrega al final del texto y vuelve a calcular las probabilidades, esta vez con el texto un poco más largo.

```text
Texto actual                              Token que se elige
"La capital de Francia es"            →   " París"
"La capital de Francia es París"      →   "."
"La capital de Francia es París."     →   (fin de la respuesta)
```

Este mecanismo de usar lo que se acaba de generar como parte de la entrada del paso siguiente se llama **autorregresión**. Es la razón por la que la respuesta aparece de a poco en pantalla: no es un efecto visual para darle suspenso, es el modo en que realmente se calcula. Cada token se produce después de que existió el anterior.

De ahí salen dos consecuencias que conviene tener presentes:

- Cada token nuevo depende de todos los anteriores, incluidos los que el propio modelo escribió. Una vez que el modelo dijo algo, eso pasa a formar parte del texto que tiene que continuar.
- El modelo no planifica la respuesta completa antes de empezar. Va decidiendo sobre la marcha. Si arranca por un camino equivocado, lo normal es que siga siendo coherente con ese camino en lugar de corregirse, porque lo que ya escribió es ahora parte de lo que tiene que continuar.

## 3. Por dentro: el recorrido de un pedido

Ahora que está claro qué se calcula, veamos cómo. Entre el texto que escribís y la probabilidad de cada token hay una serie de pasos. Los nombres pueden sonar técnicos, pero cada uno tiene una función concreta.

```text
 tu texto
    │
    ▼
 1. Tokenizar         "hola mundo" se corta en [hola] [ mundo]
    │
    ▼
 2. Convertir en IDs  cada token tiene un número en el vocabulario: [4521, 8873]
    │
    ▼
 3. Embeddings        cada número se transforma en una lista larga de números
    │                 (un vector) que representa su significado
    ▼
 4. Capas del transformer
    │                 se repiten decenas de veces; en cada una, los tokens
    │                 "se miran entre sí" (atención) y se procesa lo que juntaron
    ▼
 5. Puntajes          sale un puntaje por cada token posible del vocabulario
    │
    ▼
 6. Probabilidades    los puntajes se convierten en porcentajes que suman 100
    │
    ▼
 7. Elegir un token   se agrega al texto y se vuelve al paso 1
```

Los dos primeros pasos traducen el texto a números, porque una red neuronal solo trabaja con números. En el tercero, cada token pasa a ser un *embedding*: una lista de miles de números que funciona como una coordenada en un espacio donde las palabras de significado parecido quedan cerca (el tema *Embeddings* lo desarrolla). El cuarto paso es el corazón del modelo y es el que veremos enseguida. Los últimos pasos hacen el camino inverso: de las representaciones internas a una probabilidad por token, y de ahí a una elección.

## 4. La atención: cómo se relacionan las palabras entre sí

### El problema que resuelve

Para predecir bien lo que sigue, no alcanza con conocer cada palabra por separado: hay que entender **a qué se refiere cada una**. Mirá esta oración:

> "El gato persiguió al perro hasta que **él** se cansó."

¿Quién se cansó, el gato o el perro? Una persona lo resuelve relacionando "él" con las palabras anteriores y con lo que sabe del mundo. Un modelo necesita un mecanismo equivalente, y ese mecanismo es la **atención**.

### La idea

Cuando el modelo procesa un token, éste "mira" a todos los demás tokens del texto y decide cuánta importancia darle a cada uno. Después combina la información de los que más le importan. En el ejemplo, el token "él" puede dar mucho peso a "gato" o a "perro" según lo que el resto de la oración sugiera, y así absorber información de esa palabra.

### La analogía de la biblioteca

Para hacer eso, cada token produce tres cosas, que se llaman por sus nombres en inglés:

- Una **query** (consulta): lo que ese token está buscando.
- Una **key** (clave): de qué trata ese token, como la etiqueta en el lomo de un libro.
- Un **value** (valor): el contenido que ese token ofrece si alguien lo consulta.

Cada token compara su consulta con las claves de todos los demás. Cuanto más se parecen, más peso recibe el valor del otro token en la mezcla final. Es como entrar a una biblioteca con una pregunta, mirar las etiquetas de todos los libros y llevarte, en proporción, un poco de cada uno según cuánto se parece su etiqueta a lo que buscabas.

### La fórmula, para reconocerla

No hace falta memorizarla, pero conviene saber cómo se ve, porque aparece en cualquier texto sobre el tema:

```text
Atención(Q, K, V) = softmax( Q · Kᵀ / √d ) · V
```

Leída de adentro hacia afuera: `Q · Kᵀ` mide qué tan parecida es cada consulta a cada clave; la división por `√d` es un factor de escala para que los números no se disparen; `softmax` convierte esos puntajes en porcentajes que suman 100; y el producto final con `V` mezcla los valores según esos porcentajes.

### Cabezas y capas

La atención no se hace una sola vez. Se hacen varias **en paralelo**, llamadas *cabezas*, y cada una puede fijarse en un tipo distinto de relación: una en la gramática, otra en las referencias, otra en el tema. Y todo ese bloque se **apila muchas veces**, en capas. Las primeras capas captan patrones simples y las siguientes combinan esos patrones en ideas más abstractas.

### Por qué fue un salto

Antes de la atención, los modelos de lenguaje leían el texto en orden, una palabra a la vez, y tendían a olvidar lo que había quedado lejos. Con la atención, el modelo puede mirar todo el texto a la vez, y además puede entrenarse en paralelo, aprovechando miles de procesadores gráficos al mismo tiempo. Eso hizo posible escalar a los modelos enormes de hoy. El trabajo que introdujo la idea es *Attention Is All You Need* (2017), y la arquitectura completa se explica en el tema *Transformers*.

## 5. Parámetros: dónde vive lo que el modelo sabe

Un modelo es, en esencia, un conjunto enorme de números ajustables, llamados **parámetros** o *pesos*. Cuando se habla de un modelo "de miles de millones de parámetros", se habla de la cantidad de esos números.

Un dato importante: **no existe un lugar del modelo donde esté guardado "la capital de Francia es París"**. Ese conocimiento no está almacenado como una entrada que se pueda buscar. Quedó repartido entre muchísimos parámetros como resultado del entrenamiento, de manera parecida a como una habilidad (andar en bicicleta) queda repartida en tus conexiones neuronales y no en un cajón donde esté escrita.

Esto trae varias consecuencias prácticas:

- El conocimiento del modelo es estadístico y difuso. A veces es muy preciso y a veces aproximado, y no hay una tabla de hechos exactos que consultar.
- No se puede "editar" un dato con facilidad: no hay una celda para cambiar. Corregir lo que el modelo cree requiere reentrenarlo o darle la información correcta en el texto del pedido.
- Más parámetros y más datos suelen dar mejores resultados, de manera bastante regular (se las conoce como *leyes de escala*, descriptas por Kaplan et al. en 2020), pero los costos de entrenar y usar el modelo crecen rápido.

## 6. Cómo aprendió: el entrenamiento

El modelo llegó a tener esos parámetros ajustados mediante un proceso de entrenamiento. En la primera etapa, llamada **preentrenamiento**, se le muestran cantidades enormes de texto y se le pide, una y otra vez, lo mismo: adivinar el siguiente token. Cada vez que se equivoca, los parámetros se ajustan un poquito para que la próxima vez acierte más.

Repetido billones de veces, el modelo termina aprendiendo gramática, hechos del mundo, estilos de escritura y patrones de razonamiento. No porque nadie se los enseñe como reglas, sino porque todo eso ayuda a predecir mejor el texto siguiente. Para acertar qué viene después de "El teorema de Pitágoras dice que en un triángulo rectángulo...", hay que haber incorporado algo de matemática.

Un modelo así, que solo sabe continuar texto, todavía no se comporta como un asistente: si le escribís una pregunta, tal vez la continúe con otras preguntas. Por eso hay una segunda etapa de entrenamiento, con ejemplos de instrucciones bien respondidas y con la valoración de personas, que le enseña a **seguir instrucciones y a conversar**. Esa etapa es lo que convierte a un "predictor de texto" en el asistente que conocés. El tema *Entrenamiento* cuenta las dos etapas en detalle.

## 7. Qué sabe y qué no: dos fuentes de información

Cuando el modelo responde, usa dos fuentes muy distintas, y distinguirlas evita muchos malentendidos.

| Fuente | Qué es | Límite principal |
|---|---|---|
| **Los parámetros** | Lo que aprendió en el entrenamiento | Tiene una fecha de corte (no sabe nada posterior); puede estar desactualizado o incompleto; es difuso |
| **El contexto** | El texto que le das en este pedido | Solo cuenta lo que entra en su ventana de lectura (el tema *Contexto* lo explica) |

La consecuencia práctica es una regla simple: **si necesitás un dato preciso o reciente, ponelo vos en el texto del pedido**. No confíes en que "seguro lo sabe". Un modelo puede conocer en general cómo funciona un contrato, pero no conoce el contrato que tenés vos, y no sabe qué pasó la semana pasada.

## 8. Por qué se equivoca con aplomo

Todo lo anterior permite entender por qué un modelo a veces inventa cosas con total seguridad. Está entrenado para producir **texto plausible**, no **texto verdadero**. Si le preguntás por algo que no sabe, igual tiene que producir algún token siguiente, y lo más plausible suele ser algo que suena bien: una cita con aspecto de cita real, un número con aspecto de dato, un nombre con aspecto de nombre. Dentro del modelo no existe un detector confiable de "esto no lo sé". A este fenómeno se lo llama *alucinación* y se desarrolla en el tema *Alucinaciones y límites*.

## 9. Por qué responde distinto cada vez

Como el último paso consiste en elegir un token entre varias probabilidades, dos ejecuciones del mismo pedido pueden tomar caminos distintos. Basta que en un punto se elija el segundo candidato en lugar del primero para que el resto del texto cambie, porque, como vimos en la autorregresión, cada token condiciona a los siguientes.

Con la configuración adecuada (una temperatura baja) la respuesta se vuelve mucho más repetible, pero rara vez es completamente determinista. El tema *Muestreo* explica cómo se controla esto.

## 10. Verlo funcionando con un modelo de juguete

El ejemplo `ejemplos/mini_modelo.py` implementa la idea central con el modelo más simple posible: uno que solo mira la palabra anterior para predecir la siguiente. Un LLM hace lo mismo, pero con miles de tokens de contexto y miles de millones de parámetros.

```bash
python3 ejemplos/mini_modelo.py
```

Una parte de la salida:

```text
== Distribución de probabilidad tras 'el' (T=1) ==
  gato       40.0%  ################
  perro      30.0%  ############
  jardin     20.0%  ########
  sofa       10.0%  ####
...
  siguiente de 'dragon': (nunca lo vio: no puede predecir)
```

El ejemplo muestra cuatro cosas. Primero, que el modelo devuelve probabilidades y no una respuesta. Segundo, que la temperatura cambia esa distribución. Tercero, que distintas semillas aleatorias producen textos distintos a partir de la misma palabra. Y cuarto, que no puede predecir lo que nunca vio en su entrenamiento.

## 11. Qué cambia en cómo lo usás

Entender el mecanismo tiene consecuencias directas sobre cómo conviene trabajar con un modelo:

1. **Es un predictor de texto plausible.** Pedile cosas que puedas verificar, y verificalas.
2. **El contexto es todo lo que tiene en el momento.** Dale la información que necesita para responder, en lugar de suponer que la conoce.
3. **Cada palabra de tu pedido influye.** El texto que escribís orienta qué continuación resulta más probable, y de ahí la importancia de escribir bien el pedido (el tema *Prompting* lo trabaja).
4. **No es determinista.** Para tareas donde importa que el resultado sea repetible, bajá la temperatura y validá la salida.
5. **No sabe lo que no vio.** Los datos privados, muy recientes o muy específicos hay que aportarlos.

## Para seguir

Con esto tenés la idea completa. El tema *Transformers* abre la arquitectura por dentro y explica la atención en más detalle. El tema *Tokens y tokenización* explica cómo se corta el texto en los fragmentos con los que trabaja el modelo.

## Ver también
- [Redes neuronales](../redes-neuronales/README.md)
- [Muestreo](../muestreo/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Prompting](../prompting/README.md)
- [Transformers](../transformers/README.md)
- [Tokens y tokenización](../tokens/README.md)
- [Embeddings](../embeddings/README.md)
