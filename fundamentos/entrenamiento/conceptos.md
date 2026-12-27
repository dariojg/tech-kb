# Entrenamiento: conceptos

Un modelo recién creado no sabe nada. Este documento explica por qué etapas pasa hasta convertirse en el asistente que usás en un chat, qué hace cada una, qué lugar ocupa el *fine-tuning* que podés hacer vos y cómo decidir entre un buen prompt, RAG y fine-tuning.

## 1. La pregunta

Un modelo recién creado tiene sus parámetros al azar. ¿Cómo llega a responder una pregunta, seguir una instrucción o negarse a algo peligroso? Pasando por **etapas de entrenamiento**, cada una con un objetivo distinto.

![Las etapas del entrenamiento: preentrenamiento, ajuste por instrucciones y aprendizaje por preferencias dan un asistente; el fine-tuning es una etapa opcional posterior](diagramas/etapas.png)

Las tres primeras las hace quien crea el modelo. La cuarta, opcional, la podés hacer vos.

## 2. Etapa 1: el preentrenamiento

**Objetivo:** que el modelo aprenda a predecir el siguiente token sobre cantidades enormes de texto (libros, sitios web, código, artículos).

El ciclo es el que explica el tema *Redes neuronales*: se le da un fragmento, el modelo predice el token siguiente, se mide el error (cuánta probabilidad le dio al token correcto) y se ajustan los pesos para equivocarse menos. Se repite sobre billones de tokens. Con eso aprende, sin que nadie se lo enseñe de forma explícita, gramática, hechos, estilos, programación y patrones de razonamiento.

Un detalle clave es que **no hay etiquetas humanas**. El propio texto contiene la respuesta, que es la palabra que sigue. Esto se llama *aprendizaje autosupervisado*, y es lo que permite usar cantidades de datos que serían imposibles de etiquetar a mano.

El principio se puede ver en miniatura con un modelo de dos parámetros:

```bash
python3 ejemplos/descenso_gradiente.py
```

![El error baja de 41 a menos de 0,02 en cien pasos de entrenamiento](diagramas/descenso.png)

```text
 paso        w        b     error
    0    0.000    0.000   41.1329
   20    2.001    0.581    0.2281
   40    2.001    0.838    0.0577
   60    2.001    0.951    0.0245
   80    2.001    1.001    0.0180
  100    2.001    1.024    0.0167
```

El error baja porque los parámetros se ajustan: `w` y `b` terminan cerca de 2 y de 1, que son los valores con los que se generaron los datos. Con dos parámetros y once datos, esto toma un instante. Con miles de millones de parámetros y billones de tokens, lleva meses de cómputo en miles de GPU.

**El resultado del preentrenamiento es un *modelo base*.** Sabe muchísimo, pero se comporta como un **continuador de texto**: si le escribís "¿Cuál es la capital de Francia?", puede continuar con otra pregunta de examen en lugar de contestar, porque en sus datos las preguntas suelen estar seguidas de más preguntas.

### La escala importa

Kaplan et al. encontraron que el rendimiento mejora de manera bastante predecible al aumentar los parámetros, los datos y el cómputo. Después, Hoffmann et al. (con el modelo Chinchilla) mostraron que, para un presupuesto de cómputo dado, conviene **equilibrar** el tamaño del modelo con la cantidad de datos, y que muchos modelos estaban "sub-entrenados": eran demasiado grandes para los datos con que se los había entrenado. Es una guía general, no una ley exacta.

## 3. Etapa 2: el ajuste por instrucciones

**Objetivo:** que el modelo base pase de continuar texto a **responder lo que se le pide**.

Se lo entrena con un conjunto más pequeño de pares escritos por personas: una instrucción y su buena respuesta. El mecanismo es el mismo (ajustar pesos), pero los datos son muchos menos y están mucho más cuidados. Después de esta etapa, ante "¿Cuál es la capital de Francia?" la continuación que aprendió es "París."

## 4. Etapa 3: el aprendizaje por preferencias

**El problema:** hay muchas respuestas correctas para un mismo pedido, y es difícil escribir una única respuesta ideal para todo. En cambio, a las personas les resulta fácil **comparar**: decir "esta respuesta es mejor que aquella".

**RLHF** (*Reinforcement Learning from Human Feedback*, aprendizaje por refuerzo con retroalimentación humana) aprovecha eso. En esencia, funciona así:

1. El modelo genera varias respuestas a un mismo pedido.
2. Personas las ordenan de mejor a peor.
3. Con esos órdenes se entrena un **modelo de recompensa**, que predice cuánto le gustaría una respuesta a una persona.
4. Se ajusta el modelo principal para que produzca respuestas con recompensa alta.

Esta etapa fue la que volvió a los modelos útiles, educados y capaces de rechazar pedidos dañinos (InstructGPT, 2022). Existen variantes:

- **DPO** aprende directamente de las comparaciones, sin entrenar un modelo de recompensa aparte.
- **La IA constitucional** deja que parte de las preferencias las dé otro modelo, siguiendo una lista de principios escritos.

### Una consecuencia que conviene conocer

Optimizar lo que "le gusta a la gente" puede producir **complacencia**, es decir, la tendencia a darte la razón o a decirte lo que querés oír. El modelo fue premiado por agradar. Es una de las razones para pedirle de forma explícita que cuestione y verifique.

## 5. Etapa 4: el fine-tuning

**Fine-tuning** significa seguir entrenando un modelo ya hecho con **tus propios ejemplos**, para que se especialice en un estilo, un formato o el vocabulario de tu área. Hay dos maneras de hacerlo:

- **Completo:** se ajustan todos los pesos. Es caro y pesado.
- **Eficiente** (por ejemplo, LoRA): se congelan los pesos originales y se entrena un pequeño añadido, de pocos parámetros. Es mucho más barato y los resultados suelen ser buenos.

### Qué sí y qué no hace el fine-tuning

| Sirve para | No sirve bien para |
|---|---|
| Fijar un estilo o un tono | Agregar conocimiento factual que cambia seguido |
| Respetar un formato rígido | Que el modelo "memorice" documentos para citarlos con exactitud |
| Mejorar una tarea muy específica y repetida | Corregir un dato puntual |
| Achicar el modelo necesario (un modelo chico especializado) | Reemplazar un buen prompt |

## 6. El corte de conocimiento

El entrenamiento termina en una fecha, la **fecha de corte**, y lo que pasó después no está en los pesos. Además, el modelo sabe mejor lo que aparece mucho en sus datos y peor lo que es escaso o reciente. Por eso conviene darle en el contexto lo reciente o lo muy específico, como explican los temas *Contexto* y *RAG*.

## 7. ¿Prompt, RAG o fine-tuning?

Para decidir qué hacer cuando un modelo no resuelve bien una tarea, este árbol ordena las preguntas:

![Árbol de decisión: si un buen prompt resuelve la tarea, listo; si falta conocimiento, RAG; si falta estilo o formato consistente, fine-tuning; si no, revisar el modelo o descomponer la tarea](diagramas/decision.png)

La regla de oro es probar en este orden: **primero el prompt, después RAG y por último fine-tuning**. Cada paso cuesta más y es más difícil de deshacer.

## 8. Los datos: la parte menos visible

La calidad del modelo depende de los datos con los que se entrenó:

- **Qué texto entró** determina qué sabe y qué sesgos tiene (el tema *Alucinaciones y límites* los trata).
- **Los derechos y el consentimiento** sobre las obras usadas para entrenar son un tema legal y ético abierto, con litigios en curso.
- **La contaminación de las evaluaciones** ocurre cuando los exámenes con que se mide al modelo estaban entre sus datos de entrenamiento, y entonces los resultados salen inflados.
- **Los datos sintéticos** son texto generado por otros modelos, y parte del entrenamiento actual los usa.

## 9. Qué conviene recordar

1. Tres etapas hacen un asistente: preentrenar (saber), ajustar por instrucciones (obedecer) y aprender preferencias (agradar y ser seguro).
2. El conocimiento se fija durante el entrenamiento, y la fecha de corte es real.
3. El fine-tuning especializa el comportamiento, pero no es una buena forma de agregar hechos.
4. El orden de intentos es prompt, luego RAG y luego fine-tuning.
5. El modelo hereda lo que hay en sus datos, sesgos incluidos.

## Para seguir

Sabiendo cómo aprendió el modelo, el paso siguiente es ver qué es lo que tiene delante cuando responde y por qué no recuerda nada entre llamadas, en el tema *Contexto*.

## Ver también
- [Redes neuronales](../redes-neuronales/README.md)
- [Contexto](../contexto/README.md)
- [RAG](../rag/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
