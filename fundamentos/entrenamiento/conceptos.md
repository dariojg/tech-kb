# Entrenamiento · Conceptos

## 1. La pregunta
Un modelo recién creado tiene sus parámetros al azar y no sabe nada. ¿Cómo llega a responder una pregunta, seguir una instrucción o negarse a algo peligroso? Pasando por **etapas de entrenamiento**, cada una con un objetivo distinto.

```
 MODELO AL AZAR
      │
      ▼
 1. PREENTRENAMIENTO     aprender el lenguaje y el mundo (predecir el siguiente token)
      │                  → un "predictor de texto" que sabe mucho pero no conversa
      ▼
 2. AJUSTE POR INSTRUCCIONES   aprender a seguir pedidos (ejemplos de pedido → buena respuesta)
      │
      ▼
 3. APRENDIZAJE POR PREFERENCIAS   aprender qué respuestas prefiere la gente (RLHF y similares)
      │
      ▼
 ASISTENTE (lo que usás en un chat)
      │
      ▼ (opcional, lo hacés vos)
 4. FINE-TUNING          especializarlo en tu tarea o estilo
```

## 2. Etapa 1: preentrenamiento
**Objetivo:** que el modelo prediga el siguiente token en cantidades enormes de texto (libros, sitios web, código, artículos…).

El ciclo es el de *Redes neuronales*: dar un fragmento, predecir el token siguiente, medir el error (cuánta probabilidad le dio al token correcto) y ajustar los pesos para equivocarse menos. Se repite sobre billones de tokens. Con esto aprende, sin que nadie se lo enseñe explícitamente: gramática, hechos, estilos, programación, patrones de razonamiento. **No hay etiquetas humanas**: el propio texto contiene la "respuesta" (la palabra que sigue). Eso se llama *aprendizaje autosupervisado*, y es lo que permite usar cantidades de datos imposibles de etiquetar a mano.

Podés ver el principio en miniatura:
```bash
python3 ejemplos/descenso_gradiente.py
```
```text
 paso        w        b     error
    0    0.000    0.000   41.1329
   40    2.001    0.838    0.0577
  100    2.001    1.024    0.0167
```
El error baja porque los parámetros se van ajustando. Con 2 parámetros y 11 datos, en un instante. Con miles de millones de parámetros y billones de tokens, meses de cómputo en miles de GPU.

**Resultado del preentrenamiento:** un *modelo base*. Sabe muchísimo, pero se comporta como un **continuador de texto**: si le escribís "¿Cuál es la capital de Francia?", puede continuar con otra pregunta de examen en lugar de contestar, porque en sus datos las preguntas suelen ir seguidas de más preguntas.

### La escala importa (leyes de escala)
Kaplan et al. encontraron que el rendimiento mejora de forma **bastante predecible** al aumentar parámetros, datos y cómputo. Hoffmann et al. (Chinchilla) mostraron que, para un presupuesto de cómputo dado, conviene **balancear** el tamaño del modelo con la cantidad de datos: muchos modelos estaban "sub-entrenados" (demasiado grandes para sus datos). Es una guía general, no una ley exacta.

## 3. Etapa 2: ajuste por instrucciones (SFT)
**Objetivo:** que el modelo base pase de "continuar texto" a **responder lo que se le pide**.

Se lo entrena con un conjunto más pequeño de **pares escritos por humanos**: *instrucción → buena respuesta*. Es el mismo mecanismo (ajustar pesos), pero con datos mucho más chicos y cuidados. Ahora, ante "¿Cuál es la capital de Francia?", la continuación que aprendió es **"París."**

## 4. Etapa 3: aprendizaje por preferencias (RLHF y variantes)
**Problema:** hay muchas respuestas "correctas" y es difícil escribir una única respuesta ideal para todo. Pero a las personas les resulta fácil **comparar**: "esta respuesta es mejor que esa".

**RLHF** (*Reinforcement Learning from Human Feedback*, aprendizaje por refuerzo con retroalimentación humana), en esencia:
1. El modelo genera varias respuestas a un mismo pedido.
2. Personas las **ordenan** de mejor a peor.
3. Con esos órdenes se entrena un **modelo de recompensa** que predice "cuánto le gustaría esta respuesta a una persona".
4. Se ajusta el modelo principal para que produzca respuestas con **recompensa alta**.

Es lo que volvió a los modelos **útiles, educados y que rechazan pedidos dañinos** (InstructGPT, 2022). Variantes:
- **DPO:** aprende directamente de las comparaciones, sin entrenar un modelo de recompensa aparte.
- **IA constitucional:** parte de las preferencias las da **otro modelo** siguiendo una lista de principios escritos.

### Una consecuencia que conviene conocer
Optimizar lo que "le gusta a la gente" puede producir **complacencia**: tendencia a darte la razón o a decir lo que querés oír (*sicofancia*). El modelo fue premiado por agradar. Es una de las razones para pedirle explícitamente que cuestione y verifique.

## 5. Etapa 4: fine-tuning (lo que hacés vos)
**Fine-tuning** es **seguir entrenando** un modelo ya hecho con **tus propios ejemplos** para que se especialice (un estilo, un formato, un vocabulario de tu área).

- **Completo:** se ajustan todos los pesos. Caro y pesado.
- **Eficiente (por ejemplo, LoRA):** se congelan los pesos originales y se entrena un **pequeño añadido** de pocos parámetros. Mucho más barato y los resultados suelen ser buenos.

### Qué sí y qué no hace el fine-tuning
| Sirve para | No sirve (bien) para |
|---|---|
| fijar un **estilo o tono** | agregar **conocimiento factual** que cambie seguido |
| respetar un **formato rígido** | que "memorice" documentos para citarlos con exactitud |
| mejorar una **tarea muy específica y repetida** | corregir un dato puntual |
| achicar el modelo necesario (un modelo chico especializado) | reemplazar un buen prompt |

## 6. El corte de conocimiento
El entrenamiento termina en una fecha: la **fecha de corte**. Lo que pasó después **no está en los pesos**. Además, el modelo sabe mejor lo que aparece mucho en los datos y peor lo escaso o reciente. Por eso conviene **darle en el contexto** lo reciente o lo específico (ver el tema *Contexto* y *RAG*).

## 7. Árbol de decisión: ¿prompt, RAG o fine-tuning?

```text
¿Un buen prompt (con instrucciones y ejemplos) resuelve la tarea?
   └─ SÍ → listo. Es lo más barato y lo más fácil de cambiar.
   └─ NO → ¿falta CONOCIMIENTO (datos propios, recientes, que cambian)?
             └─ SÍ → RAG: traer el conocimiento al contexto (../rag/)
             └─ NO → ¿falta un ESTILO, FORMATO o comportamiento muy consistente?
                       └─ SÍ → considerá fine-tuning
                       └─ NO → revisá el modelo elegido o descomponé la tarea
```
Regla de oro: **probá en este orden: prompt → RAG → fine-tuning.** Cada paso cuesta más y es más difícil de deshacer.

## 8. Datos: la parte menos visible
La calidad del modelo depende de sus datos:
- **Qué texto entró** determina qué sabe y qué sesgos tiene (ver el tema *Alucinaciones y límites*).
- **Derechos y consentimiento:** el uso de obras protegidas para entrenar es un tema legal y ético abierto, con litigios en curso.
- **Contaminación de evaluaciones:** si los exámenes con que se mide al modelo estaban en sus datos de entrenamiento, los resultados se inflan.
- **Datos sintéticos:** parte del entrenamiento actual usa texto generado por otros modelos.

## 9. Lo que tenés que recordar
1. **Tres etapas hacen un asistente:** preentrenar (saber), ajustar por instrucciones (obedecer), aprender preferencias (agradar y ser seguro).
2. **El conocimiento se fija en el entrenamiento;** el corte de fecha es real.
3. **Fine-tuning especializa comportamiento, no es una buena forma de agregar hechos.**
4. **Orden de intentos: prompt, luego RAG, luego fine-tuning.**
5. **El modelo hereda lo que hay en sus datos,** incluidos sesgos.

## Para seguir
*RAG*: cómo darle conocimiento propio sin reentrenarlo.

## Ver también
- [Redes neuronales](../redes-neuronales/README.md)
- [Contexto](../contexto/README.md)
- [RAG](../rag/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
