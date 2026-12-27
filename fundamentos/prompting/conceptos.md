# Prompting: conceptos

El *prompt* es el texto que le das a un modelo para que haga algo. Escribirlo bien es una habilidad que se aprende, y se aprende mejor entendiendo por qué funciona. Este documento parte del mecanismo (el modelo continúa un texto), de ahí deriva las técnicas principales con su razón de ser y termina con una forma de probar y mejorar un prompt.

## 1. Por qué funciona un prompt

Como se vio en el tema *LLM*, el modelo **continúa el texto con la continuación más plausible**. Tu prompt es el comienzo de ese texto, y todo lo que escribís desplaza qué continuaciones resultan probables:

- Si tu pedido se parece a un texto escrito por una persona experta, la continuación más probable será técnica.
- Si tu pedido es vago, hay muchísimas continuaciones igual de plausibles y el modelo produce la más genérica.
- Si das un formato de ejemplo, la continuación más probable respeta ese formato.

De ahí sale la idea central de todo el tema: **un buen prompt no es magia, es reducir la ambigüedad** hasta que lo que querés sea lo más probable.

## 2. Los roles de una conversación

Las APIs organizan el contexto en mensajes, y cada mensaje tiene un rol:

| Rol | Para qué sirve |
|---|---|
| **system** | Reglas, personalidad y formato que valen durante toda la conversación |
| **user** | El pedido concreto de cada momento |
| **assistant** | Las respuestas del modelo; también se usa para mostrar ejemplos de cómo responder |

La regla práctica es poner en `system` lo que no cambia (quién es el asistente, qué formato usa, qué no debe hacer) y en `user` lo que cambia con cada pedido.

## 3. Anatomía de un buen pedido

Un prompt sólido suele combinar estas piezas. No hacen falta todas en cada caso:

![Las seis piezas de un buen pedido, en orden: rol y contexto, tarea, material, reglas, formato y ejemplos](diagramas/anatomia-del-pedido.png)

Para verlo en acción, este es el mismo pedido escrito de forma vaga y de forma precisa:

```text
VAGO:     Resumí esto.

PRECISO:  Sos editora de una revista de diseño. Resumí el artículo de abajo para
          lectores sin formación técnica, en 5 líneas como máximo, sin jerga.
          Terminá con una frase que diga por qué importa.

          <articulo>
          …texto…
          </articulo>
```

Cada pieza del pedido preciso **elimina continuaciones indeseadas**: la audiencia descarta el lenguaje técnico, la extensión limita el largo, el tono evita la jerga y el cierre fija cómo termina.

## 4. Las técnicas más importantes, con su razón

### a) Ser específico y explicar el porqué

"Escribí corto" deja mucho librado al modelo. "Máximo 50 palabras, porque se va a leer en la pantalla de un celular" es mejor, porque cuando el modelo conoce el motivo, generaliza bien a casos que no previste.

### b) Delimitar el material

Conviene separar las instrucciones de los datos con marcas claras, para que no se mezclen:

```text
Clasificá el comentario que está entre <comentario> y </comentario>.
<comentario>
…texto del cliente…
</comentario>
```

Además de ordenar el pedido, esto ayuda a que un texto pegado no se confunda con una instrucción. Ese riesgo se llama inyección de instrucciones y se trata en el tema *Alucinaciones y límites*.

### c) Dar ejemplos (few-shot)

Mostrar dos o tres pares de entrada y salida es la forma más potente de fijar un formato y un criterio, porque el modelo infiere el patrón. Así se descubrió con GPT-3. El ejemplo ejecutable del tema los muestra como mensajes de chat:

```bash
python3 ejemplos/armar_prompt.py
```

Cada ejemplo es un par de mensajes (`user` y `assistant`) que se coloca antes de la consulta real. Hay dos cuidados. Los ejemplos ocupan contexto en cada llamada, y si todos se parecen entre sí, el modelo tiende a copiar su forma también cuando no corresponde.

### d) Pedir que razone antes de responder

En los problemas de varios pasos, pedir que el modelo razone antes de dar la respuesta mejora los resultados (Wei et al.). La razón está en el mecanismo: el modelo genera token por token, así que si escribe los pasos intermedios, esos pasos quedan en su contexto y los usa para el paso siguiente. Es como darle un borrador.

```text
Resolvé el problema paso a paso y al final escribí "Respuesta:" con el resultado.
```

Muchos modelos actuales tienen modos de razonamiento propios, pero la idea de fondo es la misma. Cómo activarlos se consulta en la documentación del proveedor.

### e) Fijar el formato de salida

Si otro programa va a leer la respuesta, hay que pedir un formato rígido y mostrarlo con un ejemplo (por ejemplo, un JSON con campos fijos). Muchas APIs ofrecen además modos de salida estructurada que garantizan ese formato.

### f) Permitir el "no sé"

Como el modelo siempre tiene que producir algo, conviene ofrecerle una salida legítima:

```text
Si la información no alcanza para responder, decí exactamente: "No tengo datos suficientes."
```

### g) Descomponer

Una tarea grande en un solo pedido suele salir peor que varios pedidos encadenados: primero extraer, después analizar, después redactar. Cada paso es más fácil de controlar y de corregir. Esta idea es el germen de los flujos y de los agentes.

## 5. Iterar: el prompt se prueba, no se adivina

Un prompt se mejora con un ciclo corto y repetido:

![Ciclo de mejora de un prompt: escribir, probar con varios casos, mirar dónde falla y corregir, guardar la versión que funciona, y volver a probar](diagramas/ciclo-de-iteracion.png)

Un prompt que funcionó una vez no demuestra nada, porque la variación del muestreo (el tema *Muestreo* la explica) puede hacerlo fallar la vez siguiente. Por eso hay que probarlo varias veces.

## 6. Qué no funciona, o funciona poco

- **Las frases mágicas** del estilo "tomate una respiración profunda", sin sustancia detrás: el efecto es inestable y depende del modelo.
- **Pedir "sé creativo" sin criterios:** el resultado es lo más promedio de la creatividad.
- **Las amenazas y los halagos:** no hay una base sólida y pueden empeorar el tono.
- **Una lista enorme de reglas contradictorias:** el modelo no puede cumplir todo a la vez, así que conviene priorizar.
- **Suponer que el modelo ya conoce tu contexto:** no lo conoce, salvo que se lo pongas en el texto.

## 7. Una plantilla para empezar

```text
[ROL] Sos {rol} que trabaja para {destinatario}.
[TAREA] {Qué hay que hacer, en una frase.}
[REGLAS]
- {Regla 1}
- {Regla 2: qué evitar}
[FORMATO] {Cómo debe ser la salida.}
[EJEMPLO]
Entrada: {…}
Salida: {…}
[MATERIAL]
<material>
{…}
</material>
```

## Para seguir

Hasta acá, el modelo usa lo que aprendió y lo que le das en el pedido. Para entender de dónde viene lo que aprendió, el tema *Entrenamiento*.

## Ver también
- [LLM](../llm/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Muestreo](../muestreo/README.md)
- [Entrenamiento](../entrenamiento/README.md)
