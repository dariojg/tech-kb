# RAG · Práctica

## 1. Probar el ejemplo
```bash
python3 ejemplos/rag_minimo.py
```
1. Cambiá la pregunta a `¿Qué cubre la garantía?` y a `¿Cuándo atiende el servicio técnico?`. ¿Recupera el fragmento correcto en primer lugar?
2. Probá una pregunta que **no** está en el manual: `¿Hacen envíos internacionales?`. ¿Qué recupera? ¿Qué debería responder el modelo?
3. Cambiá `k` de 2 a 4. ¿Qué pasa con el ruido?

## 2. Armar tu propia base
Reemplazá `MANUAL` por 8 a 10 oraciones de un documento tuyo.
1. Hacé tres preguntas que sí estén y dos que no.
2. Anotá en cuáles falló la recuperación y por qué (palabras distintas, mala fragmentación).

## 3. La decisión de fragmentar
Tomá un texto de tres párrafos y dividilo de tres maneras: por oración, por párrafo y todo junto. Para la pregunta `¿cuál es el plazo?`:
1. ¿Qué fragmentación mantiene el contexto necesario?
2. ¿Cuál trae demasiado?

## 4. RAG con un chat real
En una herramienta que permita subir archivos (muchas lo hacen internamente con RAG):
1. Subí un documento largo tuyo.
2. Preguntá algo específico y algo que requiera ver todo el documento ("resumí los temas que se repiten").
3. **Para pensar:** ¿cuál contestó mejor y por qué?

## 5. Prompt anti-invento
Escribí el prompt del paso final de un RAG para un asistente de atención al cliente, incluyendo: usar solo la información dada, qué decir si no alcanza, y citar la fuente.

## Autoevaluación
1. ¿Qué problemas de pegar todo en el prompt resuelve RAG?
2. ¿Cuáles son las dos fases de un sistema RAG?
3. ¿Qué efecto tiene el tamaño de los fragmentos?
4. ¿Por qué una búsqueda híbrida puede rendir mejor?
5. ¿Qué dos cosas hay que evaluar por separado?
6. ¿Para qué tipo de pregunta RAG es débil?
7. ¿Cuándo preferirías fine-tuning en lugar de RAG?

<details><summary>Pistas</summary>

1. Tamaño de la ventana, costo y el efecto "perdido en el medio".
2. Preparar el índice y responder cada pregunta.
3. Muy chicos pierden contexto; muy grandes diluyen y gastan.
4. Combina sinónimos (semántica) con términos exactos (palabras clave).
5. Si recuperó lo correcto, y si respondió bien con eso.
6. Las que requieren ver todo el corpus.
7. Para estilo y formato, no para conocimiento.
</details>
