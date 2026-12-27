# RAG · Conceptos

## 1. El problema
Querés que un modelo conteste preguntas sobre **tus** documentos: el manual de tu empresa, tus notas, un contrato. Tres obstáculos:
1. **No los conoce:** no estaban en su entrenamiento (*Entrenamiento*).
2. **No entran todos en el contexto:** tenés cientos de páginas (*Contexto*).
3. **Pegar todo es caro y empeora la respuesta** ("perdido en el medio").

## 2. La idea
Hacer lo que hace una persona con una consulta en una biblioteca: **no leer todos los libros, buscar los pasajes relevantes y responder con eso delante.**

```text
        PREGUNTA
           │
           ▼
   1. BUSCAR en tus documentos los fragmentos más relevantes
           │
           ▼
   2. ARMAR EL PROMPT:  instrucciones + fragmentos encontrados + pregunta
           │
           ▼
   3. EL MODELO RESPONDE basándose en lo que tiene delante
```
Las tres letras: **R**ecuperación (buscar), **A**umentada (se agrega al prompt), **G**eneración (el modelo escribe).

## 3. El sistema completo, en dos fases

### Fase A: preparar los documentos (se hace una vez, o cuando cambian)
```text
documentos ──▶ 1. LIMPIAR ──▶ 2. FRAGMENTAR ──▶ 3. EMBEBER ──▶ 4. GUARDAR en un índice
                                  (chunks)       (vectores)      (base de vectores)
```
1. **Fragmentar (chunking):** partir los documentos en trozos de tamaño manejable. Es una decisión clave (ver sección 4).
2. **Embeber:** convertir cada fragmento en un vector (*Embeddings*).
3. **Guardar:** en un índice que permita buscar por cercanía.

### Fase B: responder (cada pregunta)
```text
pregunta ──▶ embeber ──▶ buscar los k vectores más cercanos ──▶ traer esos fragmentos
        ──▶ armar el prompt ──▶ modelo ──▶ respuesta (+ citar los fragmentos)
```

## 4. Las decisiones que más pesan

### Tamaño de los fragmentos
- **Muy chicos:** pierden el contexto ("el plazo es de 10 días" sin saber de qué).
- **Muy grandes:** diluyen el significado y gastan contexto.
- Práctica común: trozos de unos cientos de tokens, con **solapamiento** entre vecinos para no cortar una idea al medio, y respetando títulos y párrafos.

### Cuántos fragmentos traer (k)
- **Pocos:** puede faltar la pieza clave.
- **Muchos:** meten ruido y gastan contexto.
En el ejemplo ejecutable se ve: con `k=2`, el primer resultado es el correcto y el segundo ya es ruido.

### Cómo buscar
- **Semántica (embeddings):** encuentra paráfrasis y sinónimos.
- **Por palabras clave:** exacta, buena para nombres, códigos y términos técnicos.
- **Híbrida:** combina ambas; suele rendir mejor.
- **Reordenamiento (*re-ranking*):** traer más candidatos y que un segundo paso los ordene mejor.

### El prompt
Tiene que decir **explícitamente** que use solo la información dada y qué hacer cuando no alcanza:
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
Este ejemplo usa una búsqueda por palabras (TF-IDF) para que corra sin instalar nada; en un sistema real, esa parte se reemplaza por **embeddings**. Notá que un detalle mínimo (*reembolso* contra *reembolsos*) rompía la búsqueda hasta normalizar las palabras: **la calidad de la recuperación decide la calidad de toda la respuesta.**

## 6. RAG frente a las alternativas

| | Prompt con todo pegado | RAG | Fine-tuning |
|---|---|---|---|
| Cantidad de datos | limitada por la ventana | muy grande | grande |
| Datos que cambian | hay que repegar | se actualiza el índice | hay que reentrenar |
| Podés mostrar la fuente | sí | **sí, naturalmente** | no |
| Costo por consulta | alto si es mucho texto | moderado | bajo |
| Costo de armarlo | nulo | medio | alto |
| Mejor para | pocos documentos | **conocimiento propio** | estilo y formato |

## 7. Ventajas y límites

**Ventajas**
- Conocimiento **actualizable** sin reentrenar.
- **Citas:** podés mostrar de qué fragmento salió cada respuesta y verificarlo.
- Reduce los inventos al ponerle los datos delante (no los elimina).
- Control de acceso: podés traer solo lo que cada persona puede ver.

**Límites**
- **Si la búsqueda falla, el modelo responde sin lo importante** (y puede inventar igual).
- Es débil para preguntas que requieren **recorrer todo el corpus** ("¿qué temas se repiten en todos los informes?"): el recorte por relevancia no ve el conjunto.
- Los documentos mal escaneados, tablas e imágenes complican el armado.
- Agrega piezas para mantener (índice, actualización, evaluación).

## 8. Cómo saber si anda: evaluarlo en dos partes
Un RAG falla en dos lugares distintos, y hay que medirlos por separado:
1. **¿Recuperó los fragmentos correctos?** (si no, el modelo no tiene con qué).
2. **Dado lo recuperado, ¿respondió bien y sin inventar?**

Armá un conjunto de **preguntas con su respuesta esperada y el fragmento donde está**, y probá cada vez que cambies algo.

## 9. Variantes (nombres que vas a encontrar)
- **RAG agéntico:** el modelo decide **cuándo y qué buscar**, con la búsqueda como una herramienta (ver *Uso de herramientas (tool use)*).
- **Búsqueda con herramientas en lugar de índice:** para código, a veces alcanza con buscar archivos por nombre y contenido en tiempo real.
- **Grafos de conocimiento:** guardar relaciones entre entidades para consultar conexiones.

## Para seguir
Para entender por qué incluso con RAG puede inventar: *Alucinaciones y límites*.

## Ver también
- [Entrenamiento](../entrenamiento/README.md)
- [Contexto](../contexto/README.md)
- [Embeddings](../embeddings/README.md)
- [Uso de herramientas (tool use)](../tool-use/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
