# LLM · Conceptos

> Antes de leer esto conviene conocer las redes neuronales (*Redes neuronales*): un LLM es una, y los "parámetros" y el "entrenamiento" son los que ahí se explican.

## 1. La idea central: predecir lo que viene

Un LLM hace **una sola cosa**: dado un texto, calcular **qué fragmento de texto (token) es más probable que venga después**. Todo lo demás (responder preguntas, resumir, programar) sale de aplicar esa operación una y otra vez.

```text
Entrada:   "La capital de Francia es"
El modelo calcula una distribución de probabilidad sobre TODO su vocabulario:

   " París"      →  92 %
   " una"        →   2 %
   " Lyon"       →   1 %
   " la"         → 0.8 %
   … miles de opciones más con probabilidades diminutas …
```
Importante: el modelo **no devuelve "la respuesta"**. Devuelve **probabilidades**. Después, otro paso (el *muestreo*, ver *Muestreo*) elige uno.

## 2. Generar es repetir ese paso (autorregresión)

Para producir una respuesta larga, el modelo hace el paso anterior **muchas veces**, agregando cada vez lo que eligió:

```text
"La capital de Francia es"             → elige " París"
"La capital de Francia es París"       → elige "."
"La capital de Francia es París."      → elige <fin>
```
Por eso la respuesta **aparece palabra por palabra** en pantalla: no es un efecto visual, es cómo se calcula. Cada token nuevo depende de todos los anteriores, incluidos los que el propio modelo generó.

Consecuencia importante: **el modelo no "planea" la respuesta completa de antemano y después la escribe**. Va decidiendo sobre la marcha. Si arranca por un camino equivocado, tiende a seguir coherente con ese camino.

## 3. El recorrido completo de un pedido

```
 tu texto
    │
    ▼
 1. TOKENIZAR        "hola mundo" → [hola][ mundo]            (ver ../tokens/)
    │
    ▼
 2. NÚMEROS (IDs)    [hola][ mundo] → [4521, 8873]
    │
    ▼
 3. EMBEDDINGS       cada ID → un vector de miles de números  (ver ../embeddings/)
    │
    ▼
 4. CAPAS DEL TRANSFORMER   (se repiten decenas de veces)
    │   atención: cada token "mira" a los otros y toma lo relevante
    │   + una red que procesa lo que juntó
    ▼
 5. PUNTAJES         un puntaje por cada token posible del vocabulario
    │
    ▼
 6. PROBABILIDADES   los puntajes se convierten en % que suman 100
    │
    ▼
 7. ELEGIR UN TOKEN  (muestreo)  →  se agrega al texto  →  volver al paso 1
```

## 4. La atención: el mecanismo que lo cambió todo

### El problema que resuelve
Para predecir bien, hay que saber **a qué se refiere cada palabra**. Mirá:

> "El gato persiguió al perro hasta que **él** se cansó."

¿"Él" es el gato o el perro? Para saberlo hay que **relacionar** "él" con las palabras anteriores. La atención es el mecanismo con el que el modelo hace estas relaciones.

### La idea intuitiva
Cada token, al ser procesado, **mira a todos los demás y decide cuánta atención prestarle a cada uno**. Luego combina la información de los que más le importan. Así, "él" puede "absorber" información de "gato" o de "perro" según el contexto.

### La analogía de la biblioteca
Cada token genera tres cosas:
- **Query (consulta):** "qué estoy buscando".
- **Key (clave):** "de qué trato yo", como la etiqueta de un libro.
- **Value (valor):** "qué contenido ofrezco".

Cada token compara su *query* con las *keys* de todos los demás. Cuanto más se parecen, más peso tiene el *value* de ese otro token en la mezcla final.

### La fórmula (para reconocerla, no para memorizarla)
```text
Atención(Q, K, V) = softmax( Q · Kᵀ / √d ) · V
```
- `Q · Kᵀ`: qué tan parecida es cada consulta a cada clave (puntajes).
- `√d`: un factor de escala para que los números no se disparen.
- `softmax`: convierte puntajes en porcentajes que suman 100.
- `· V`: mezcla los valores según esos porcentajes.

### Cabezas y capas
- Se hacen **varias atenciones en paralelo** (*cabezas*), y cada una puede fijarse en un tipo de relación distinta (gramática, referencia, tema…).
- Se **apilan muchas capas**: las primeras captan patrones simples, las siguientes combinan patrones en ideas más abstractas.

Por qué fue un salto: antes, los modelos procesaban el texto **en orden, una palabra a la vez**, y se les olvidaba lo lejano. La atención permite **mirar todo el texto a la vez** y entrenar en paralelo, lo que habilitó escalar a modelos enormes. Paper: *Attention Is All You Need* (2017).

## 5. Parámetros: dónde "vive" lo que sabe

Un modelo es un conjunto enorme de números (los **parámetros** o *pesos*). Los "miles de millones de parámetros" de los que se habla son esos números. No hay un cajón donde esté "la capital de Francia"; el dato quedó **distribuido** en muchísimos parámetros como resultado del entrenamiento.

Qué implica:
- El conocimiento es **estadístico y difuso**, no una tabla de hechos exactos.
- **No se puede "editar" un dato** fácilmente: no hay una celda que cambiar.
- Más parámetros y más datos suelen dar mejores resultados, de forma bastante regular (*leyes de escala*, Kaplan et al.), pero con costos que crecen rápido.

## 6. Cómo aprendió: la tarea de entrenamiento

Durante el **preentrenamiento** se le muestran cantidades enormes de texto y se le pide siempre lo mismo: **adivinar el siguiente token**. Cada vez que se equivoca, se ajustan un poco los parámetros para que la próxima vez acierte más. Repetido billones de veces, aprende gramática, hechos, estilos, y patrones de razonamiento, **porque todo eso ayuda a predecir mejor**.

Después viene un entrenamiento adicional para que **siga instrucciones y converse** en lugar de solo continuar texto (ver *Entrenamiento*). Eso es lo que convierte un "predictor de texto" en un asistente.

## 7. Qué sabe y qué no: dos fuentes de información

Al responder, el modelo usa dos fuentes:

| Fuente | Qué es | Límite |
|---|---|---|
| **Conocimiento en los parámetros** | lo aprendido en el entrenamiento | tiene **fecha de corte**; puede estar desactualizado o incompleto; es difuso |
| **El contexto** | el texto que le das en este pedido | solo lo que entra en la ventana (ver *Contexto*) |

Regla práctica: **si necesitás un dato preciso o reciente, ponelo en el contexto**; no confíes en que "lo sabe".

## 8. Por qué alucina (la explicación corta)

El modelo está entrenado para producir **texto plausible**, no **texto verdadero**. Si le preguntás por algo que no sabe, **igual tiene que producir algún token siguiente**, y lo más plausible suele ser algo que *suena* bien. No hay en su interior un detector fiable de "esto no lo sé". Por eso inventa citas, números o nombres con total aplomo. Se profundiza en *Alucinaciones y límites*.

## 9. Determinismo: por qué responde distinto cada vez
Como el último paso **elige un token entre probabilidades**, dos ejecuciones del mismo pedido pueden elegir caminos distintos. Con la configuración adecuada (temperatura baja) se vuelve mucho más repetible, pero rara vez es 100 % determinista. Se ve en *Muestreo*.

## 10. Ver todo esto funcionando
El ejemplo `ejemplos/mini_modelo.py` implementa la idea con el modelo más simple posible: **solo mira la palabra anterior**. Un LLM hace lo mismo con miles de tokens de contexto y miles de millones de parámetros.

```bash
python3 ejemplos/mini_modelo.py
```
Salida (resumida):
```text
== Distribución de probabilidad tras 'el' (T=1) ==
  gato       40.0%  ################
  perro      30.0%  ############
  jardin     20.0%  ########
  sofa       10.0%  ####
...
  siguiente de 'dragon': (nunca lo vio: no puede predecir)
```
Lo que muestra: (1) el modelo devuelve **probabilidades**, no una respuesta; (2) la temperatura **cambia la distribución**; (3) distintas semillas dan **textos distintos**; (4) **no puede predecir lo que nunca vio** en el entrenamiento.

## 11. Implicancias prácticas (lo que cambia cómo lo usás)

1. **Es un predictor de texto plausible:** pedile cosas verificables y verificá.
2. **El contexto es todo lo que tiene en el momento:** dale la información que necesita.
3. **Cada palabra de tu pedido influye:** el prompt orienta qué continuación es más probable (ver *Prompting*).
4. **No es determinista:** para tareas donde importa la repetibilidad, bajá la temperatura y validá la salida.
5. **No sabe lo que no vio:** datos privados, recientes o muy específicos hay que aportarlos.

## Para seguir
*Transformers*: la arquitectura por dentro, con la atención en detalle. Después *Tokens y tokenización*: qué son esos "fragmentos de texto" con los que trabaja el modelo.

## Ver también
- [Redes neuronales](../redes-neuronales/README.md)
- [Muestreo](../muestreo/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Prompting](../prompting/README.md)
- [Transformers](../transformers/README.md)
- [Tokens y tokenización](../tokens/README.md)
