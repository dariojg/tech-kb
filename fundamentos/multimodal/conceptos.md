# Multimodal: conceptos

Un modelo multimodal maneja más de un tipo de dato: texto, imágenes, audio, video. Este documento explica cómo es posible, y para eso muestra cómo se convierte cada tipo de dato en números, cómo "ve" un modelo una imagen, cómo se relacionan una foto y una descripción, y cómo se genera una imagen a partir de ruido.

## 1. La idea de fondo: todo se puede convertir en números

Una red neuronal solo procesa números (el tema *Redes neuronales* lo explica). Lo que se hace con el texto, que es partirlo en tokens y convertirlos en vectores, se puede hacer con **cualquier tipo de dato**, siempre que se lo transforme en números de una manera útil. Un modelo es **multimodal** si maneja más de una **modalidad** (texto, imagen, audio, video).

| Modalidad | Cómo se convierte en números |
|---|---|
| **Texto** | Tokens, luego números de identificación y luego embeddings |
| **Imagen** | Una grilla de píxeles, donde cada píxel tiene valores de color |
| **Audio** | Una secuencia de valores de presión sonora en el tiempo, o su espectrograma |
| **Video** | Una secuencia de imágenes, más el audio |

## 2. Las imágenes: una grilla de números

Una imagen en escala de grises es una **matriz** en la que cada número es el brillo de un píxel. Una imagen a color tiene tres matrices, una para el rojo, otra para el verde y otra para el azul. El ejemplo del tema trabaja con una imagen diminuta de 12 por 12:

```bash
python3 ejemplos/imagen_como_numeros.py
```

La imagen que usa el ejemplo, vista como números, es la que aparece abajo (0 es negro y 1 es blanco). Las líneas amarillas son los cortes en parches, que se explican en la sección siguiente.

![Una imagen de 12 por 12 píxeles, donde cada celda muestra su valor 0 o 1, dividida en nueve parches de 4 por 4](diagramas/parches.png)

Una foto de 1000 por 1000 píxeles tiene **un millón de números por canal de color**. Es demasiado para tratar cada uno como una "palabra" suelta, y por eso hace falta agruparlos.

## 3. Cómo "ve" un modelo: los parches

Una forma de usar un transformer con imágenes es **cortar la imagen en parches** (por ejemplo, cuadraditos de 16 por 16 píxeles) y tratar **cada parche como si fuera un token**. Cada parche se convierte en un vector (un embedding) y la secuencia de vectores entra al transformer. El trabajo que propuso esto se llama, justamente, *An Image is Worth 16x16 Words*.

En el ejemplo, la imagen de 12 por 12 se corta en parches de 4 por 4, lo que da nueve parches de 16 números cada uno, que son los nueve recuadros de la figura anterior. A partir de ahí, la atención (que explica el tema *Transformers*) relaciona los parches entre sí: un parche que contiene un ojo se vincula con el que contiene la nariz.

**El resultado es que el mismo transformer que procesa texto sirve para procesar imágenes.**

## 4. Unir texto e imagen: un espacio compartido

Para que un modelo relacione "un perro en la playa" con una foto de un perro en la playa, hace falta **representar ambas cosas en el mismo espacio de significado**, como explica el tema *Embeddings*.

**CLIP** (Radford et al.) lo logra entrenando dos redes, una para imágenes y otra para texto, con millones de pares formados por una foto y su descripción. El entrenamiento empuja a que **una foto y su descripción correcta queden cerca**, y a que las descripciones incorrectas queden lejos.

![Una foto de un perro y el texto «un perro corriendo» producen vectores cercanos; el texto «una taza de café» produce un vector lejano](diagramas/clip.png)

Esto sirve para tres cosas: buscar imágenes con texto, clasificar sin tener ejemplos y **guiar la generación de imágenes**, porque el texto del pedido se convierte en un vector que orienta al generador.

## 5. Modelos que entienden imágenes y responden con texto

Un asistente al que le subís una foto y le preguntás "¿qué dice este cartel?" combina tres piezas:

![Una foto pasa por un codificador de imagen y se convierte en una secuencia de vectores; esos vectores entran al modelo de lenguaje junto con la pregunta en texto y el modelo responde en texto](diagramas/vision.png)

1. Un **codificador de imagen** convierte la foto en una secuencia de vectores.
2. Esos vectores se **insertan en el contexto** del modelo de lenguaje, junto con tu pregunta, como si fueran "tokens de imagen".
3. El modelo de lenguaje responde en texto.

Esto tiene tres consecuencias prácticas:

- Una imagen **ocupa contexto**, a menudo el equivalente a cientos o miles de tokens. Conviene consultar cómo la cuenta tu proveedor.
- El modelo puede **fallar en los detalles finos**, como el texto muy chico, contar objetos o las relaciones espaciales precisas, de la misma manera que el texto falla al contar letras.
- El modelo **puede alucinar lo que "ve"** (el tema *Alucinaciones y límites* lo explica), así que conviene verificar lo importante.

## 6. Generar imágenes: los modelos de difusión

Los generadores actuales de imágenes y de video suelen ser **modelos de difusión**. Su idea tiene dos mitades.

### El camino hacia adelante: agregar ruido

Es la parte fácil y no requiere aprender nada. Se toma una imagen y se le **agrega ruido de a poco**, hasta que queda solo ruido, como la estática de un televisor sin señal. El ejemplo lo muestra con la misma imagen de 12 por 12:

![Cuatro versiones de la misma imagen con 0, 50, 85 y 100 por ciento de ruido: la forma se va perdiendo hasta que no se ve nada](diagramas/ruido.png)

### El camino hacia atrás: lo que se aprende

Se entrena una red neuronal para **deshacer un paso**: dada una imagen con ruido, predice cuánto ruido tiene, para poder quitarlo un poco. Se la entrena con millones de imágenes y con niveles de ruido distintos.

### Generar es ir del ruido a la imagen

Para generar una imagen se parte de ruido puro y se repite ese paso muchas veces, quitando un poco de ruido cada vez:

![De ruido puro a una imagen nítida en decenas de pasos; en cada paso el texto del pedido orienta qué se quita](diagramas/difusion-inversa.png)

Como cada paso se puede **orientar con un texto**, mediante vectores del estilo de los de CLIP, la imagen que emerge coincide con el pedido. Es como un escultor que parte de un bloque informe y va quitando lo que sobra, mirando una descripción de lo que quiere lograr.

### Detalles que importan

- **Difusión latente** (por ejemplo, Stable Diffusion): en lugar de trabajar sobre los píxeles, el modelo trabaja sobre una versión comprimida de la imagen, lo que lo hace mucho más rápido.
- **Semilla:** el ruido inicial sale de un número aleatorio. La misma semilla con el mismo pedido da la misma imagen, que es un control de repetibilidad análogo al del muestreo de texto (el tema *Muestreo* lo explica).
- **Guía** (*guidance*): un parámetro que controla cuánto debe obedecer el modelo al texto. Si es alto, la imagen es más fiel al pedido pero menos natural; si es bajo, el modelo tiene más libertad.
- **Prompt negativo:** en algunos sistemas, es lo que querés evitar.
- También existen modelos **autorregresivos** de imágenes, que generan por parches como se genera el texto, y enfoques que mezclan ambos.

## 7. Audio y video

- **Del audio al texto** (transcripción): el sonido se convierte en una representación, por ejemplo un espectrograma, y un modelo la traduce a texto.
- **Del texto a la voz:** es el camino inverso, y produce la forma de onda o su representación.
- **Video:** es una secuencia de imágenes con **coherencia en el tiempo**. Es más difícil, porque hay que mantener consistentes los objetos y el movimiento entre cuadros, y es mucho más costoso en cómputo.

## 8. Qué cambia al usar modelos multimodales

1. **Una imagen son tokens de contexto.** Cuestan y compiten con el texto.
2. **Verificá lo que el modelo dice que ve**, sobre todo los detalles y el texto dentro de imágenes.
3. **En difusión, la misma semilla con el mismo pedido da resultados repetibles**, y cambiar un detalle cambia mucho el resultado.
4. **Pedir una imagen es hacer prompting**: sujeto, estilo, composición, luz y formato.
5. **Hay cuestiones legales y éticas** que no son un detalle: los datos de entrenamiento y los derechos de autor, la imitación de estilos y de personas, los *deepfakes* y la procedencia del contenido son parte de usar estas herramientas con criterio.

## Para seguir

El tema *Agente y harness* explica cómo se arma un agente que combina un modelo, herramientas (incluidas las que ven o generan imágenes) y un bucle.

## Ver también
- [Redes neuronales](../redes-neuronales/README.md)
- [Tokens y tokenización](../tokens/README.md)
- [Transformers](../transformers/README.md)
- [Embeddings](../embeddings/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Muestreo](../muestreo/README.md)
- [Prompting](../prompting/README.md)
- [Agente y harness](../agente-y-harness/README.md)
