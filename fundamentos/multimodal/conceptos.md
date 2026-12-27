# Multimodal · Conceptos

## 1. La idea de fondo: todo se puede convertir en números
Una red neuronal solo procesa números (*Redes neuronales*). Lo que hicimos con el texto (partirlo en tokens y convertirlos en vectores) se puede hacer con **cualquier tipo de dato**, siempre que se lo transforme en números de una forma útil. Un modelo es **multimodal** si maneja más de una **modalidad** (texto, imagen, audio, video).

| Modalidad | Cómo se convierte en números |
|---|---|
| **Texto** | tokens → IDs → embeddings (*Tokens y tokenización*) |
| **Imagen** | una grilla de píxeles; cada píxel tiene valores de color |
| **Audio** | una secuencia de valores de presión sonora en el tiempo, o su espectrograma |
| **Video** | una secuencia de imágenes (y audio) |

## 2. Imágenes: una grilla de números
Una imagen en escala de grises es una **matriz** donde cada número es el brillo de un píxel. Una a color tiene tres matrices (rojo, verde, azul).

```bash
python3 ejemplos/imagen_como_numeros.py
```
```text
== 1. La imagen son números (0 = negro, 1 = blanco) ==
  0 0 0 0 1 1 1 1 0 0 0 0
  0 0 0 1 1 1 1 1 1 0 0 0
  ...
  ... 12x12 = 144 números
```
Una foto de 1000×1000 píxeles son **un millón de números por canal**: demasiado para tratar cada uno como una "palabra" suelta. Hace falta agruparlos.

## 3. Cómo "ve" un modelo: parches (Vision Transformer)
Una forma de usar un transformer con imágenes es **cortarla en parches** (por ejemplo, cuadraditos de 16×16 píxeles) y tratar **cada parche como un token**:

```text
imagen ──▶ cortar en parches ──▶ cada parche → un vector (embedding) ──▶ transformer
```
El paper se llama justamente *An Image is Worth 16x16 Words*. A partir de ahí, la atención (*Transformers*) relaciona parches entre sí: un parche de "ojo" se vincula con el de "nariz". El ejemplo muestra el corte:
```text
== 2. Parches de 4x4: cada parche es como un 'token visual' ==
  9 parches de 4x4 (16 números cada uno)
```
**Resultado:** el mismo transformer que procesa texto sirve para imágenes.

## 4. Unir texto e imagen: el espacio compartido (CLIP)
Para que un modelo relacione "un perro en la playa" con una foto de un perro en la playa, hace falta **representar ambos en el mismo espacio de significado** (*Embeddings*).

**CLIP** (Radford et al.) entrena dos redes —una para imágenes y otra para texto— con millones de pares (foto, descripción), de modo que **foto y descripción correcta queden cerca** y las incorrectas lejos.

```text
 foto de perro ──▶ [codificador de imagen] ──▶ ●  ← cerca ─┐
                                                           ├─ similitud alta
 "un perro corriendo" ──▶ [codificador de texto] ──▶ ●  ──┘
 "una taza de café"   ──▶ [codificador de texto] ──▶ ○   ← lejos
```
Usos: buscar imágenes con texto, clasificar sin ejemplos, y **guiar la generación de imágenes** (el texto del pedido se convierte en un vector que orienta al generador).

## 5. Modelos que entienden imágenes y responden con texto
Un asistente al que le subís una foto y le preguntás "¿qué dice este cartel?" combina:
1. Un **codificador de imagen** que convierte la foto en una secuencia de vectores.
2. Esos vectores se **insertan en el contexto** del modelo de lenguaje junto con tu pregunta (como si fueran "tokens de imagen").
3. El modelo de lenguaje responde en texto.

Consecuencias prácticas:
- Una imagen **ocupa contexto** (*Contexto*), a menudo el equivalente a cientos o miles de tokens: consultá cómo la cuenta tu proveedor.
- Puede **fallar en detalles finos** (texto muy chico, contar objetos, relaciones espaciales precisas), igual que el texto falla contando letras.
- **Puede alucinar** lo que "ve" (*Alucinaciones y límites*): verificá lo importante.

## 6. Generar imágenes: modelos de difusión
Los generadores actuales de imágenes y video suelen ser **modelos de difusión**.

### La idea (en dos mitades)
**Camino hacia adelante (fácil, sin aprender):** tomar una imagen y **agregarle ruido de a poco** hasta que queda solo ruido, estática pura.

```text
imagen ─▶ un poco de ruido ─▶ más ruido ─▶ mucho ruido ─▶ ruido puro
```
El ejemplo lo muestra en ASCII:
```text
== Difusión hacia adelante: nivel de ruido 0 %  ==   ....####....   (la forma se ve)
== nivel de ruido 50 % ==                            ..+.+##+..+.   (se adivina)
== nivel de ruido 100 % ==                           .#.##.#+##.#   (nada)
```

**Camino hacia atrás (lo que se aprende):** entrenar una red neuronal para **deshacer un paso**: dada una imagen con ruido, **predecir cuánto ruido tiene** para poder quitarlo un poco. Se entrena con millones de imágenes y niveles de ruido distintos.

### Generar = ir de ruido a imagen
```text
ruido puro ─▶ quitar un poco ─▶ quitar otro poco ─▶ … ─▶ imagen nítida
                  (decenas de pasos, cada uno con la red entrenada)
```
Como cada paso se puede **orientar con un texto** (vía vectores del estilo de CLIP), la imagen que emerge **coincide con el pedido**. Es como un escultor que parte de un bloque informe y va quitando de a poco lo que sobra, mirando una descripción de lo que quiere lograr.

### Detalles que importan
- **Modelo de difusión latente** (Stable Diffusion): en lugar de trabajar sobre los píxeles, trabaja sobre una **versión comprimida** de la imagen, lo que lo hace mucho más rápido.
- **Semilla:** el ruido inicial viene de un número aleatorio; **la misma semilla y el mismo pedido dan la misma imagen** (control de repetibilidad, análogo al muestreo de texto, *Muestreo*).
- **Guía (*guidance*):** un parámetro que controla **cuánto debe obedecer el texto**: alto = fiel al pedido pero menos natural; bajo = más libre.
- **Prompt negativo:** en algunos sistemas, lo que querés evitar.
- Hay también modelos **autorregresivos** de imágenes (generan por parches, como el texto) y enfoques que mezclan ambos.

## 7. Audio y video
- **Audio a texto (transcripción):** el sonido se convierte en una representación (por ejemplo un espectrograma) y un modelo la traduce a texto.
- **Texto a voz:** el camino inverso; produce la forma de onda o su representación.
- **Video:** una secuencia de imágenes con **coherencia en el tiempo**. Es más difícil: hay que mantener objetos y movimiento consistentes entre cuadros, y es mucho más costoso en cómputo.

## 8. Qué cambia para vos al usar modelos multimodales
1. **Una imagen son tokens de contexto:** cuestan y compiten con el texto.
2. **Verificá lo que dice que ve,** sobre todo detalles y texto en imágenes.
3. **La misma semilla y el mismo pedido dan resultados repetibles** en difusión; cambiar un detalle cambia mucho.
4. **El pedido de imagen es prompting** (*Prompting*): sujeto, estilo, composición, luz, formato.
5. **Cuestiones legales y éticas:** datos de entrenamiento y derechos de autor, imitación de estilos y personas, **deepfakes**, procedencia del contenido. No son detalles: son parte de usar estas herramientas con criterio.

## Para seguir
*Agente y harness*: cómo se arma un agente que combina un modelo, herramientas (incluidas las que ven o generan imágenes) y un bucle.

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
