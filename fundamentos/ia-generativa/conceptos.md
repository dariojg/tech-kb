# IA generativa · Conceptos

Objetivo de este archivo: que al terminar puedas explicar con tus palabras qué es un modelo, cómo "aprende", qué lo hace *generativo* y qué lugar ocupa un LLM entre todo lo que se llama "IA".

## 1. El mapa: círculos dentro de círculos

```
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
"IA" es el círculo grande y vago. Un LLM (modelo de lenguaje grande) es el círculo más chico: **un tipo específico de IA generativa, que es un tipo de aprendizaje profundo, que es un tipo de aprendizaje automático**. Cuando alguien dice "la IA" casi siempre quiere decir ese círculo chico.

## 2. Programar reglas contra aprender de ejemplos

**Escenario:** querés un filtro de correo basura.

**Forma clásica (programar reglas):** escribís a mano.
```python
def es_spam(mail):
    return "ganaste un premio" in mail.lower() or "haz clic aquí" in mail.lower()
```
Funciona hasta que el spammer cambia la frase. Tenés que reescribir reglas sin fin.

**Forma de aprendizaje automático:** en vez de escribir reglas, le das al sistema **miles de mails ya clasificados** ("spam" / "no spam") y un procedimiento para que **encuentre solo las reglas** que separan unos de otros.

La diferencia de fondo:
| | Programación clásica | Aprendizaje automático |
|---|---|---|
| Vos escribís | las reglas | los ejemplos |
| El sistema produce | respuestas | las reglas (el modelo) |
| Si algo cambia | reescribís reglas | volvés a entrenar con datos nuevos |

## 3. Qué es un "modelo"

Un **modelo** es, en el fondo, **una función matemática con muchos números ajustables** llamados **parámetros** (o *pesos*). Recibe una entrada y devuelve una salida.

- **Antes de entrenar:** los parámetros son casi aleatorios; el modelo responde cualquier cosa.
- **Entrenar:** mostrarle ejemplos, medir cuánto se equivoca (el *error* o *pérdida*) y **ajustar los parámetros un poquito para equivocarse menos**. Se repite millones de veces.
- **Después de entrenar:** los parámetros quedan fijos. Eso es "el modelo": un archivo enorme de números.
- **Inferencia:** usar el modelo ya entrenado para obtener una respuesta. Es lo que pasa cada vez que le escribís a un chat.

Analogía: un estudiante que hace miles de ejercicios con respuestas y se corrige cada vez; al final del curso "sabe", y en el examen ya no se corrige más. Entrenamiento = estudiar. Inferencia = rendir el examen.

Dato clave: **el conocimiento del modelo está repartido en sus parámetros**, no guardado en una base de datos de hechos que pueda consultar. Esto explica muchas de sus rarezas (se ve en el tema *LLM* y en el tema *Entrenamiento*).

## 4. Qué significa "generativa"

Hay dos grandes tipos de tareas:

- **Discriminativa:** dada una entrada, **elegir una etiqueta**. "¿Este mail es spam?", "¿esta foto es un gato?". La salida es una categoría.
- **Generativa:** dada una entrada (o nada), **producir algo nuevo** parecido a los datos con los que aprendió. "Escribime un mail", "dibujame un gato".

La idea matemática: un modelo generativo aprende **cómo se distribuyen los datos** (qué es probable y qué no) y después **muestrea** de esa distribución para crear ejemplos nuevos. Lo que genera no es una copia: es algo plausible según lo aprendido.

## 5. Las familias de modelos generativos

| Familia | Qué genera | Idea central |
|---|---|---|
| **Modelos de lenguaje (LLM)** | texto y código | predecir el siguiente fragmento de texto |
| **Modelos de difusión** | imágenes, video, audio | empezar con ruido y "limpiarlo" paso a paso hasta que aparezca una imagen coherente con el pedido |
| **Multimodales** | mezcla de texto, imagen, audio | un solo modelo que entiende y/o produce varios tipos de datos |

Cada una tiene su propio mecanismo, pero comparten lo de arriba: parámetros, entrenamiento con muchos datos, e inferencia que muestrea.

### Estrecha o general
Todos los sistemas de IA que existen hoy son **IA estrecha**: hacen bien una tarea o un conjunto de tareas. Los modelos de lenguaje actuales son notablemente amplios, pero con límites claros. La **IA general** (AGI), un sistema que iguala a un humano en la amplitud de tareas cognitivas, es un concepto discutido y sin definición única: se trata en *IA general (AGI)*.

## 6. Por qué ahora (y no hace 20 años)

Tres cosas coincidieron:
1. **Datos:** internet dejó una cantidad enorme de texto e imágenes disponibles.
2. **Cómputo:** las GPU permitieron entrenar modelos con miles de millones de parámetros.
3. **Una arquitectura que escala:** el **transformer** (2017), que se entrena en paralelo y mejora de forma regular al agrandarlo. Paper: *Attention Is All You Need*.

Hitos útiles de recordar: el transformer (2017), GPT-3 (2020, mostró que un modelo grande podía hacer tareas nuevas solo con ejemplos en el pedido), y el ajuste con retroalimentación humana (2022, la base para que los modelos conversen y sigan instrucciones).

## 7. Lo que NO es un modelo generativo

Esta lista evita errores caros:
- **No es una base de datos.** No busca un dato guardado; produce una respuesta plausible desde sus parámetros.
- **No es un buscador.** No consulta internet a menos que el sistema que lo rodea le dé esa herramienta.
- **No tiene memoria entre conversaciones** por sí mismo (se ve en el tema *Contexto*).
- **No es una persona ni "entiende" como una.** Pero tampoco es "solo autocompletar" en el sentido trivial: para predecir bien, aprende estructuras de lenguaje, hechos y razonamientos parciales. La verdad está en el medio, y se lo evalúa por lo que hace, no por una definición.
- **No garantiza que lo que dice sea verdad.** Optimiza que suene plausible (se ve en el tema *Alucinaciones y límites*).

## 8. Vocabulario mínimo (para poder leer sobre el tema)

| Término | Significa |
|---|---|
| **Modelo** | la función entrenada; un archivo de parámetros |
| **Parámetro / peso** | cada número ajustable del modelo |
| **Entrenamiento** | ajustar parámetros con datos para reducir el error |
| **Inferencia** | usar el modelo ya entrenado |
| **Pérdida (loss)** | medida de cuánto se equivoca el modelo |
| **Red neuronal** | tipo de modelo hecho de capas de operaciones simples |
| **Transformer** | la arquitectura de red detrás de los LLM actuales |
| **LLM** | *Large Language Model*: modelo de lenguaje con muchísimos parámetros |
| **Token** | el fragmento de texto con el que trabaja un LLM |
| **Prompt** | el texto de entrada que le das al modelo |
| **Dataset** | el conjunto de datos de entrenamiento |
| **Multimodal** | que maneja más de un tipo de dato (texto, imagen, audio) |

## 9. Cómo seguir
Ahora que tenés el mapa, el siguiente paso es ver con qué están hechos los modelos: *Redes neuronales*. Después, el círculo más chico: *LLM*.

## Ver también
- [LLM](../llm/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [IA general (AGI)](../ia-general/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Tokens y tokenización](../tokens/README.md)
- [Redes neuronales](../redes-neuronales/README.md)
