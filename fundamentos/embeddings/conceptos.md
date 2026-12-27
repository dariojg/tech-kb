# Embeddings · Conceptos

## 1. El problema: los números no entienden de significado

Un modelo solo opera con números. Un token es un ID (por ejemplo, 4521). Pero ese número es **arbitrario**: que "gato" sea 4521 y "perro" 4522 no significa nada. Si el modelo trabajara con IDs, no tendría forma de saber que "gato" se parece más a "perro" que a "mesa".

Necesitamos una representación donde **estar cerca signifique parecerse**.

## 2. La idea: un mapa del significado

Un **embedding** es una **lista de números (un vector)** que ubica una palabra, frase, documento o imagen como un **punto en un espacio**. Los conceptos parecidos quedan cerca; los distintos, lejos.

Imaginá un mapa de dos dimensiones con "tamaño" y "peligrosidad":
```text
peligrosidad
   ▲
   │        • tigre          • león
   │
   │   • gato
   │                 • perro            (cerca: ambos mascotas)
   │
   └───────────────────────────────▶ tamaño
         • hámster      • elefante
```
Los embeddings reales hacen lo mismo, pero **no con 2 dimensiones sino con cientos o miles**, y **nadie elige qué significa cada dimensión**: el modelo las aprende solo, de leer muchísimo texto. Una dimensión puede terminar capturando algo como "lo formal", otra "lo relacionado con comida", y la mayoría capturan combinaciones que no tienen nombre humano.

## 3. Cómo se mide "qué tan cerca"

La medida más usada es la **similitud coseno**: mide el **ángulo** entre dos vectores.

```text
coseno = 1    →  mismo sentido (muy parecidos)
coseno = 0    →  perpendiculares (sin relación)
coseno = -1   →  opuestos
```
Se usa el ángulo y no la distancia porque lo que importa es **hacia dónde apunta** el vector, no su largo.

```python
import math

def coseno(a, b):
    num = sum(x * y for x, y in zip(a, b))
    den = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
    return num / den
```

## 4. De dónde salen: aprender por contexto

La intuición viene de una frase famosa de la lingüística: *"conocerás una palabra por las que la acompañan"*. Si "gato" y "perro" aparecen en contextos parecidos ("mi ___ duerme en el sofá"), el modelo los ubica cerca.

En word2vec (2013) se entrenó una red para **predecir una palabra a partir de las vecinas**; los vectores que quedaron dentro de la red resultaron tener estructura de significado. Hoy los embeddings salen de modelos transformer enteros y representan **frases y documentos**, no solo palabras.

## 5. La aritmética del significado

Una consecuencia llamativa: las **relaciones** quedan codificadas como **direcciones**. La demostración clásica:

```text
rey − hombre + mujer ≈ reina
```
Restar "hombre" quita la parte "masculino"; sumar "mujer" pone "femenino"; queda algo cercano a "reina". Lo podés ver (con vectores armados a mano para que se entienda la geometría):

```bash
python3 ejemplos/embeddings_juguete.py
```
```text
== 2. Aritmética de significados: rey - hombre + mujer ==
  palabra más cercana: reina
```
En modelos reales funciona de forma aproximada y ruidosa, no exacta.

## 6. Usos

| Uso | Cómo funciona |
|---|---|
| **Búsqueda semántica** | convertís los documentos y la consulta en vectores; devolvés los documentos más cercanos. Encuentra "restablecer la clave" cuando buscás "olvidé mi contraseña" aunque no compartan palabras |
| **RAG** | la búsqueda semántica trae los fragmentos relevantes para ponerlos en el contexto (ver *RAG*) |
| **Agrupar y clasificar** | puntos cercanos forman grupos temáticos |
| **Recomendar** | "lo más cercano a lo que te gustó" |
| **Detectar duplicados** | dos textos casi iguales tienen vectores casi iguales |

## 7. Los embeddings dentro del LLM
Cuando un LLM procesa texto (*LLM*), el **primer paso después de tokenizar** es convertir cada token en su embedding. Todo el cálculo posterior (atención, capas) opera sobre esos vectores. Además existen **modelos de embeddings** dedicados, más chicos, que solo producen vectores para buscar y comparar; no generan texto.

## 8. Bases de datos de vectores
Si tenés miles o millones de vectores, comparar cada uno con la consulta es lento. Las **bases de vectores** (FAISS, pgvector, y servicios dedicados) usan índices que encuentran los **vecinos más cercanos de forma aproximada y rápida**. Para pocos documentos, una lista y un bucle alcanzan.

## 9. Lo que tenés que recordar
1. **Un embedding es un punto en un mapa de significado;** cercanía = parecido.
2. **Se mide con coseno,** no con comparación de palabras.
3. **Resuelve lo que la búsqueda por palabras no:** sinónimos y paráfrasis.
4. **No es perfecto:** puede traer algo "parecido pero equivocado". Siempre conviene mirar lo recuperado.
5. **Embeddings de modelos distintos no se pueden mezclar:** cada modelo tiene su propio espacio.

## Para seguir
*Contexto*: qué ve el modelo en cada llamada y por qué no tiene memoria. Más adelante, *RAG* usa embeddings para traer **solo lo relevante** al contexto.

## Ver también
- [RAG](../rag/README.md)
- [LLM](../llm/README.md)
- [Contexto](../contexto/README.md)
