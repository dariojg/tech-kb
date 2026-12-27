# Prompting · Conceptos

## 1. Por qué un prompt funciona (el principio de todo)

Recordá lo central: el modelo **continúa el texto con la continuación más plausible** (*LLM*). Tu prompt es **el comienzo del texto**. Todo lo que escribís **desplaza qué continuaciones son probables**.

- Si tu pedido se parece a un texto de un experto técnico, la continuación probable es técnica.
- Si es vago, hay muchísimas continuaciones igual de plausibles y sale **la más genérica**.
- Si das un formato de ejemplo, la continuación más probable respeta ese formato.

Por eso **un buen prompt no es magia: es reducir la ambigüedad** hasta que lo que querés sea lo más probable.

## 2. Los roles de una conversación

Las APIs organizan el contexto en mensajes con rol (*Contexto*):

| Rol | Para qué |
|---|---|
| **system** | reglas, personalidad y formato que valen **toda la conversación** |
| **user** | el pedido concreto |
| **assistant** | las respuestas del modelo; también se usa para **mostrar ejemplos** de cómo responder |

Poné en `system` lo que no cambia (quién es, qué formato usa, qué no debe hacer) y en `user` lo que cambia en cada pedido.

## 3. Anatomía de un buen pedido

Un prompt sólido suele tener estas piezas (no hacen falta todas siempre):

```text
1. ROL/CONTEXTO     Quién sos y para quién trabajás.
2. TAREA            Qué hay que hacer, en una frase clara.
3. MATERIAL         Los datos o textos sobre los que trabajar (delimitados).
4. REGLAS           Qué incluir y qué evitar.
5. FORMATO          Cómo tiene que ser la salida.
6. EJEMPLOS         Uno o dos casos de entrada → salida esperada.
```

Mismo pedido, de vago a preciso:

```text
VAGO:     Resumí esto.

PRECISO:  Sos editora de una revista de diseño. Resumí el artículo de abajo para
          lectores sin formación técnica, en 5 líneas como máximo, sin jerga.
          Terminá con una frase que diga por qué importa.

          <articulo>
          …texto…
          </articulo>
```
Fijate cómo cada pieza **elimina continuaciones indeseadas**: la audiencia, la extensión, el tono y el cierre.

## 4. Las técnicas más importantes, con su razón

### a) Ser específico y explicar el porqué
Mal: "Escribí corto." Mejor: "Máximo 50 palabras, porque se va a leer en una pantalla de celular." Cuando el modelo conoce el motivo, generaliza mejor a casos que no previste.

### b) Delimitar el material
Separá instrucciones de datos con marcas claras, para que no se mezclen:
```text
Clasificá el comentario que está entre <comentario> y </comentario>.
<comentario>
…texto del cliente…
</comentario>
```
Además de ordenar, ayuda a evitar que un texto pegado se confunda con instrucciones (relacionado con la inyección de instrucciones, ver *Alucinaciones y límites*).

### c) Ejemplos (few-shot)
Mostrar **2 o 3 pares entrada → salida** es la forma más potente de fijar formato y criterio. El modelo infiere el patrón (así se descubrió en GPT-3). El ejemplo ejecutable lo muestra como mensajes de chat:

```bash
python3 ejemplos/armar_prompt.py
```
Cada ejemplo es un par `user` / `assistant` antes de la consulta real. Dos cuidados: los ejemplos **ocupan contexto en cada llamada**, y si todos tus ejemplos se parecen, el modelo tiende a **copiar su forma** también cuando no corresponde.

### d) Pedir razonamiento (cadena de pensamiento)
Para problemas con varios pasos, pedir que **razone antes de responder** mejora los resultados (Wei et al.). Por qué: el modelo genera token a token (*LLM*); si escribe los pasos intermedios, **esos pasos quedan en su contexto y los usa** para el paso siguiente. Es darle un borrador.
```text
Resolvé el problema paso a paso y al final escribí "Respuesta:" con el resultado.
```
Muchos modelos actuales tienen modos de razonamiento propios; la idea de fondo es la misma. Consultá la documentación del proveedor sobre cómo activarlos.

### e) Fijar el formato de salida
Si otro programa va a leer la respuesta, pedí un formato rígido y mostrado con un ejemplo (por ejemplo un JSON con campos fijos). Muchas APIs ofrecen además modos de salida estructurada que **garantizan** el formato.

### f) Permitir "no sé"
Como el modelo siempre tiene que producir algo, ofrecele una salida legítima:
```text
Si la información no alcanza para responder, decí exactamente: "No tengo datos suficientes."
```

### g) Descomponer
Una tarea grande en un solo pedido suele salir peor que **varios pedidos encadenados**: primero extraer, después analizar, después redactar. Cada paso es más fácil de controlar y de corregir. Esta idea es el germen de los flujos y agentes.

## 5. Iterar: el prompt se prueba, no se adivina
1. Escribí una primera versión.
2. Probala con **varios casos**, incluidos los difíciles.
3. Mirá **dónde falla** y agregá la pieza que lo evita (una regla, un ejemplo).
4. Repetí. Guardá las versiones que funcionan.

Un prompt que funcionó una vez **no demuestra nada**: por la variación del muestreo (*Muestreo*) puede fallar la siguiente. Probá varias veces.

## 6. Qué NO funciona (o funciona poco)
- **Frases mágicas** ("tomate una respiración profunda") sin sustancia: el efecto es inestable y depende del modelo.
- **Pedir "sé creativo"** sin criterios: da lo más promedio de la creatividad.
- **Amenazas o halagos:** no hay base sólida y pueden empeorar el tono.
- **Una lista enorme de reglas contradictorias:** el modelo no puede cumplir todo; priorizá.
- **Asumir que "ya sabe" tu contexto:** no lo sabe salvo que lo pongas (*Contexto*).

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
Hasta acá, el modelo usa lo que aprendió y lo que le das. Para entender de dónde viene lo aprendido: *Entrenamiento*.

## Ver también
- [LLM](../llm/README.md)
- [Contexto](../contexto/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Muestreo](../muestreo/README.md)
- [Entrenamiento](../entrenamiento/README.md)
