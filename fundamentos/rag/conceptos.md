# RAG: conceptos

RAG (*Retrieval-Augmented Generation*, generación aumentada por recuperación) es la técnica para que un modelo responda preguntas sobre documentos que no conoce. Este documento explica el problema que resuelve, cómo se arma el sistema completo, qué decisiones pesan más, cómo se compara con las alternativas y cómo saber si funciona.

## 1. El problema

Querés que un modelo conteste preguntas sobre **tus** documentos: el manual de tu empresa, tus notas, un contrato. Hay tres obstáculos:

1. **El modelo no los conoce**, porque no estaban en su entrenamiento.
2. **No entran todos en el contexto.** Tenés cientos de páginas y la ventana de lectura del modelo es limitada.
3. **Pegar todo es caro y además empeora la respuesta.** Cuando el contexto es larguísimo, el modelo tiende a pasar por alto lo que queda en el medio (se lo conoce como el problema de "perdido en el medio").

## 2. La idea

La solución imita lo que hace una persona que consulta una biblioteca. No lee todos los libros: busca los pasajes relevantes y responde con esos pasajes delante.

![Una pregunta se resuelve en tres pasos: recuperar fragmentos relevantes, aumentar el prompt con ellos y generar la respuesta](diagramas/idea-rag.png)

Las tres letras de la sigla nombran esos pasos: **R**ecuperación (buscar), **A**umentada (lo encontrado se agrega al prompt) y **G**eneración (el modelo escribe la respuesta).

## 3. El sistema completo, en dos fases

Para que la búsqueda sea rápida, el trabajo se divide en dos momentos. Primero se preparan los documentos, una sola vez (o cada vez que cambian). Después, con cada pregunta, se busca y se responde.

### Fase A: preparar los documentos

![Los documentos se limpian, se fragmentan, se convierten en vectores y se guardan en un índice](diagramas/fase-a-preparar.png)

1. **Limpiar** los documentos: quitar lo que estorba (encabezados repetidos, restos de formato).
2. **Fragmentar** (*chunking*): partirlos en trozos de tamaño manejable. Es una decisión clave y se discute en la sección siguiente.
3. **Embeber**: convertir cada fragmento en un vector, como explica el tema *Embeddings*.
4. **Guardar** los vectores en un índice que permita buscar por cercanía.

### Fase B: responder cada pregunta

![La pregunta se convierte en vector, se buscan los fragmentos más cercanos en el índice, se arma el prompt y el modelo responde citando los fragmentos](diagramas/fase-b-responder.png)

La pregunta se transforma en un vector con el mismo método que se usó para los fragmentos, se buscan en el índice los *k* vectores más cercanos, se traen esos fragmentos, se arma el prompt y el modelo responde. Conviene que la respuesta cite los fragmentos que usó, para poder verificarla.

## 4. Las decisiones que más pesan

### El tamaño de los fragmentos

Si son **muy chicos**, pierden el contexto: "el plazo es de 10 días" no dice de qué. Si son **muy grandes**, diluyen el significado y gastan lugar del contexto. Una práctica común es usar trozos de unos cientos de tokens, con **solapamiento** entre vecinos (para no cortar una idea por la mitad) y respetando los títulos y los párrafos.

### Cuántos fragmentos traer (k)

Si traés **pocos**, puede faltar la pieza clave. Si traés **muchos**, entra ruido y se gasta contexto. En el ejemplo ejecutable del tema se ve con `k=2`: el primer resultado es el correcto y el segundo ya es ruido.

### Cómo buscar

Hay cuatro enfoques, que se pueden combinar:

- La **búsqueda semántica** (con embeddings) encuentra paráfrasis y sinónimos.
- La **búsqueda por palabras clave** es exacta, y sirve para nombres, códigos y términos técnicos.
- La **búsqueda híbrida** combina las dos anteriores y suele rendir mejor que cualquiera por separado.
- El **reordenamiento** (*re-ranking*) trae más candidatos de los necesarios y deja que un segundo paso los ordene mejor.

### El prompt

El prompt tiene que decir **explícitamente** que se use solo la información entregada y qué hacer cuando no alcanza:

```text
Respondé usando SOLO la información de abajo. Si no alcanza, decí que no lo sabés.
Citá el fragmento que usaste.

INFORMACIÓN:
- {fragmento 1}
- {fragmento 2}

PREGUNTA: {pregunta}
```

## 5. Verlo funcionando

```bash
python3 ejemplos/rag_minimo.py
```

```text
Pregunta: ¿Cuánto tarda el reembolso?

== Fragmentos recuperados (con puntaje) ==
  0.12  Los reembolsos se acreditan en la tarjeta original dentro de los 10 días hábiles.
  0.10  El producto no cubre daños por agua ni golpes ocasionados por el uso indebido.

== Prompt que se le enviaría al modelo ==
Respondé usando SOLO la información de abajo. Si no alcanza, decí que no lo sabés.
…
```

Este ejemplo usa una búsqueda por palabras (TF-IDF) para correr sin instalar nada. En un sistema real, esa parte se reemplaza por embeddings. Una lección del ejemplo: un detalle mínimo (*reembolso* contra *reembolsos*) rompía la búsqueda hasta normalizar las palabras. **La calidad de la recuperación decide la calidad de toda la respuesta.**

## 6. RAG frente a las alternativas

| | Pegar todo en el prompt | RAG | Fine-tuning |
|---|---|---|---|
| Cantidad de datos | Limitada por la ventana de contexto | Muy grande | Grande |
| Si los datos cambian | Hay que volver a pegar | Se actualiza el índice | Hay que reentrenar |
| Se puede mostrar la fuente | Sí | **Sí, de manera natural** | No |
| Costo por consulta | Alto si es mucho texto | Moderado | Bajo |
| Costo de armarlo | Nulo | Medio | Alto |
| Mejor para | Pocos documentos | **Conocimiento propio** | Estilo y formato |

## 7. Ventajas y límites

**Ventajas**

- El conocimiento se puede **actualizar** sin reentrenar nada.
- Permite **citar**: se puede mostrar de qué fragmento salió cada respuesta y verificarlo.
- **Reduce las invenciones** al poner los datos delante del modelo (no las elimina).
- Permite **controlar el acceso**: se puede traer solo lo que cada persona tiene permiso de ver.

**Límites**

- Si la búsqueda falla, el modelo responde sin lo importante, y puede inventar igual.
- Es débil para preguntas que requieren **recorrer todo el conjunto** ("¿qué temas se repiten en todos los informes?"), porque el recorte por relevancia nunca ve la totalidad.
- Los documentos mal escaneados, las tablas y las imágenes complican la preparación.
- Agrega piezas para mantener: el índice, su actualización y su evaluación.

## 8. Cómo saber si funciona

Un sistema RAG puede fallar en dos lugares distintos, y conviene medirlos por separado:

1. **¿Recuperó los fragmentos correctos?** Si no, el modelo no tiene con qué responder.
2. **Con lo recuperado, ¿respondió bien y sin inventar?**

Una buena práctica es armar un conjunto de preguntas con su respuesta esperada y el fragmento donde está esa respuesta, y repetir la prueba cada vez que cambies algo del sistema.

## 9. Variantes con las que te vas a cruzar

- **RAG agéntico.** El modelo decide cuándo y qué buscar, y la búsqueda es una herramienta más (el tema *Uso de herramientas* lo explica).
- **Búsqueda con herramientas en lugar de índice.** Para código, a veces alcanza con buscar archivos por nombre y contenido en tiempo real.
- **Grafos de conocimiento.** Guardan las relaciones entre entidades para poder consultar conexiones.

## Para seguir

El tema *Uso de herramientas* generaliza esta idea: la búsqueda de fragmentos es una herramienta más, entre muchas otras que el modelo puede pedir.

## Ver también
- [Entrenamiento](../entrenamiento/README.md)
- [Contexto](../contexto/README.md)
- [Embeddings](../embeddings/README.md)
- [Uso de herramientas (tool use)](../tool-use/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
