# IA generativa: conceptos

Objetivo de este documento: que al terminar puedas explicar con tus palabras qué es un modelo, cómo aprende, qué lo hace "generativo" y qué lugar ocupa un modelo de lenguaje dentro de todo lo que se llama "IA".

## 1. El mapa: círculos dentro de círculos

La expresión "inteligencia artificial" se usa para cosas muy distintas, y por eso conviene empezar con un mapa. Cada término de este esquema es un caso particular del que lo rodea:

```text
┌──────────────────────────────────────────────────────────────┐
│ INTELIGENCIA ARTIFICIAL: sistemas que hacen tareas que       │
│ requerirían inteligencia humana                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ APRENDIZAJE AUTOMÁTICO: el sistema aprende reglas      │  │
│  │ a partir de ejemplos, no se las escribe un humano      │  │
│  │  ┌──────────────────────────────────────────────────┐  │  │
│  │  │ APRENDIZAJE PROFUNDO: redes neuronales de muchas │  │  │
│  │  │ capas                                            │  │  │
│  │  │  ┌────────────────────────────────────────────┐  │  │  │
│  │  │  │ IA GENERATIVA: modelos que producen        │  │  │  │
│  │  │  │ contenido nuevo (texto, imagen, audio…)    │  │  │  │
│  │  │  │   ┌──────────────────────────────────────┐ │  │  │  │
│  │  │  │   │ LLM: generativa para texto           │ │  │  │  │
│  │  │  │   └──────────────────────────────────────┘ │  │  │  │
│  │  │  └────────────────────────────────────────────┘  │  │  │
│  │  └──────────────────────────────────────────────────┘  │  │
│  └────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────┘
```

"IA" es el círculo más grande y más vago. Un LLM (modelo de lenguaje grande, por *Large Language Model*) es el círculo más chico: un tipo de IA generativa, que a su vez es un tipo de aprendizaje profundo, que a su vez es un tipo de aprendizaje automático. Cuando hoy alguien dice "la IA" en una conversación cotidiana, casi siempre se refiere a ese círculo más chico.

## 2. Dos maneras de resolver un problema: escribir reglas o aprender de ejemplos

Para entender qué cambió con el aprendizaje automático, imaginá que querés construir un filtro de correo basura.

La **forma clásica** consiste en que una persona escriba las reglas a mano:

```python
def es_spam(mail):
    return "ganaste un premio" in mail.lower() or "haz clic aquí" in mail.lower()
```

Esto funciona hasta que quien manda el correo basura cambia la frase. A partir de ahí hay que reescribir las reglas, y el trabajo no termina nunca.

La **forma del aprendizaje automático** invierte el planteo. En lugar de escribir las reglas, le das al sistema miles de correos ya clasificados ("spam" o "no spam") y un procedimiento para que encuentre por su cuenta las reglas que separan unos de otros. Las reglas que el sistema encuentra son lo que se llama el *modelo*.

| | Programación clásica | Aprendizaje automático |
|---|---|---|
| Lo que escribís vos | las reglas | los ejemplos |
| Lo que produce el sistema | las respuestas | las reglas (el modelo) |
| Cuando algo cambia | reescribís las reglas | volvés a entrenar con datos nuevos |

## 3. Qué es un modelo

Un **modelo** es, en el fondo, una función matemática con muchos números ajustables, que se llaman **parámetros** (o *pesos*). Recibe una entrada y devuelve una salida. Su vida tiene tres momentos:

- **Antes de entrenar**, los parámetros tienen valores casi aleatorios y el modelo responde cualquier cosa.
- **Durante el entrenamiento**, se le muestran ejemplos, se mide cuánto se equivoca (esa medida se llama *error* o *pérdida*) y se ajustan los parámetros un poquito para que se equivoque menos. Esto se repite millones de veces.
- **Después de entrenar**, los parámetros quedan fijos. Eso es "el modelo": un archivo, muy grande, lleno de números. Usarlo para obtener una respuesta se llama **inferencia**, y es lo que ocurre cada vez que le escribís a un asistente.

Una analogía útil es la de un estudiante que hace miles de ejercicios con respuestas y se corrige cada vez. Al terminar el curso "sabe", y en el examen ya no se corrige más: aplica lo que aprendió. El entrenamiento equivale a estudiar y la inferencia a rendir el examen.

Un punto central para lo que sigue: **el conocimiento del modelo está repartido entre sus parámetros**. No está guardado en una base de datos de hechos que el modelo consulte. Esto explica muchas de sus rarezas, que se verán en los temas *LLM* y *Entrenamiento*.

## 4. Qué significa "generativa"

Las tareas que se le dan a un modelo se pueden dividir en dos grandes tipos.

Las tareas **discriminativas** consisten en elegir una etiqueta para una entrada: "¿este correo es spam?", "¿esta foto muestra un gato?". La salida es una categoría.

Las tareas **generativas** consisten en producir algo nuevo, parecido a los datos con los que el modelo aprendió: "escribime un correo", "dibujame un gato". La salida es un contenido.

La idea matemática detrás es la siguiente. Un modelo generativo aprende **cómo se distribuyen los datos**, es decir, qué cosas son probables y cuáles no. Después **muestrea** esa distribución, que quiere decir sacar ejemplos de ella, y así crea contenido nuevo. Lo que genera no es una copia de algo que vio: es algo plausible según lo que aprendió.

## 5. Las familias de modelos generativos

Distintos tipos de contenido se generan con mecanismos diferentes:

| Familia | Qué genera | Idea central |
|---|---|---|
| **Modelos de lenguaje (LLM)** | texto y código | predecir el siguiente fragmento de texto |
| **Modelos de difusión** | imágenes, video, audio | partir de ruido y "limpiarlo" paso a paso hasta que aparezca una imagen coherente con el pedido |
| **Modelos multimodales** | mezcla de texto, imagen y audio | un solo modelo que entiende o produce varios tipos de dato |

Cada familia tiene su propio mecanismo, pero todas comparten lo visto arriba: parámetros, entrenamiento con muchos datos e inferencia que muestrea.

### IA estrecha e IA general

Todos los sistemas de IA que existen hoy son **IA estrecha**: hacen bien una tarea o un conjunto de tareas. Los modelos de lenguaje actuales son notablemente amplios, pero tienen límites claros. La **IA general** (AGI, por *Artificial General Intelligence*) designa un sistema capaz de igualar a una persona en la amplitud de tareas cognitivas. Es un concepto discutido y sin una definición única, y se trata en el tema *IA general*.

## 6. Por qué ahora y no hace veinte años

Las ideas básicas del aprendizaje automático tienen décadas. Lo que cambió en los últimos años fue que coincidieron tres cosas:

1. **Datos.** Internet dejó disponible una cantidad enorme de texto e imágenes.
2. **Capacidad de cálculo.** Las placas de video (GPU) permitieron entrenar modelos con miles de millones de parámetros.
3. **Una arquitectura que escala.** El **transformer** (2017) se puede entrenar en paralelo y mejora de manera regular a medida que se lo agranda. El trabajo que lo presentó se llama *Attention Is All You Need*.

Tres hitos sirven como referencia temporal: el transformer (2017), el modelo GPT-3 (2020), que mostró que un modelo grande podía hacer tareas nuevas con solo ver algunos ejemplos dentro del pedido, y el ajuste con retroalimentación humana (2022), que es la base de que los modelos actuales conversen y sigan instrucciones.

## 7. Lo que un modelo generativo no es

Esta lista previene errores que salen caros:

- **No es una base de datos.** No busca un dato guardado: produce una respuesta plausible a partir de sus parámetros.
- **No es un buscador.** No consulta internet, salvo que el sistema que lo rodea le dé esa herramienta.
- **No tiene memoria entre conversaciones** por sí mismo. El tema *Contexto* lo explica.
- **No es una persona, ni "entiende" de la misma manera que una.** Pero tampoco es "solo autocompletar" en un sentido trivial: para predecir bien, aprende estructuras del lenguaje, hechos y formas parciales de razonamiento. La descripción más justa está en el medio, y conviene evaluarlo por lo que hace antes que por una definición.
- **No garantiza que lo que dice sea verdad.** Está optimizado para que suene plausible. Este límite se desarrolla en el tema *Alucinaciones y límites*.

## 8. Vocabulario mínimo

Estos términos aparecen en todo el repositorio:

| Término | Significado |
|---|---|
| **Modelo** | la función entrenada; en la práctica, un archivo de parámetros |
| **Parámetro o peso** | cada uno de los números ajustables del modelo |
| **Entrenamiento** | ajustar los parámetros con datos para reducir el error |
| **Inferencia** | usar el modelo ya entrenado |
| **Pérdida (*loss*)** | medida de cuánto se equivoca el modelo |
| **Red neuronal** | tipo de modelo hecho de capas de operaciones simples |
| **Transformer** | la arquitectura de red que hay detrás de los LLM actuales |
| **LLM** | *Large Language Model*: modelo de lenguaje con muchísimos parámetros |
| **Token** | fragmento de texto con el que trabaja un LLM |
| **Prompt** | el texto de entrada que le das al modelo |
| **Dataset** | el conjunto de datos con el que se entrena |
| **Multimodal** | que maneja más de un tipo de dato (texto, imagen, audio) |

## Para seguir

Con el mapa en la cabeza, el paso siguiente es ver con qué están hechos los modelos, en el tema *Redes neuronales*. Después se llega al círculo más chico, en el tema *LLM*.

## Ver también
- [Redes neuronales](../redes-neuronales/README.md)
- [LLM](../llm/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [IA general](../ia-general/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
