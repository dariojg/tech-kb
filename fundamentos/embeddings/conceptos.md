# Embeddings: conceptos

Un embedding es la manera en que un modelo convierte algo (una palabra, una frase, un documento, una imagen) en una lista de números que captura su significado. Este documento explica por qué hace falta, cómo se imagina, cómo se mide el parecido entre dos significados y para qué se usa. Es la base de la búsqueda semántica y del tema *RAG*.

## 1. El problema: los números no entienden de significado

Un modelo solo opera con números. En el tema *Tokens y tokenización* se vio que cada token se convierte en un número de identificación, por ejemplo 4521. Pero ese número es **arbitrario**: que "gato" sea el 4521 y "perro" el 4522 no significa nada. Si el modelo trabajara solo con esos números, no tendría manera de saber que "gato" se parece más a "perro" que a "mesa".

Hace falta otra representación, una donde **estar cerca signifique parecerse**.

## 2. La idea: un mapa del significado

Un **embedding** es una lista de números (un *vector*) que ubica una palabra, una frase, un documento o una imagen como un **punto en un espacio**. Los conceptos parecidos quedan cerca y los distintos quedan lejos.

Para imaginarlo, pensá en un mapa de solo dos dimensiones, "tamaño" y "peligrosidad":

![Mapa con seis animales ubicados según su tamaño y su peligrosidad: tigre y león juntos arriba a la derecha, gato y perro cerca entre sí, hámster y elefante en otros rincones](diagramas/mapa-de-significado.png)

Gato y perro quedan cerca porque se parecen en ambas dimensiones, y tigre y león también. El elefante está lejos de todos porque es muy grande pero poco peligroso.

Los embeddings reales hacen lo mismo, pero con **cientos o miles de dimensiones** en lugar de dos. Y **nadie elige qué significa cada dimensión**: el modelo las aprende solo, leyendo muchísimo texto. Una dimensión puede terminar capturando algo como "lo formal", otra "lo relacionado con la comida", y la mayoría capturan combinaciones que no tienen nombre humano.

## 3. Cómo se mide qué tan cerca están

La medida más usada es la **similitud coseno**, que mide el **ángulo** entre dos vectores.

![Tres casos: coseno 1 si los vectores apuntan al mismo lado, 0 si son perpendiculares, −1 si apuntan en sentidos opuestos](diagramas/coseno.png)

Se usa el ángulo y no la distancia porque lo que importa es hacia dónde apunta el vector, no cuán largo es. Calcularlo en código toma pocas líneas:

```python
import math

def coseno(a, b):
    num = sum(x * y for x, y in zip(a, b))
    den = math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b))
    return num / den
```

## 4. De dónde salen: aprender por el contexto

La intuición viene de una frase famosa de la lingüística: se conoce una palabra por las que la acompañan. Si "gato" y "perro" aparecen en contextos parecidos (como "mi ___ duerme en el sofá"), el modelo los ubica cerca.

En 2013, el método llamado word2vec entrenó una red para predecir una palabra a partir de las vecinas. Los vectores que quedaron dentro de esa red resultaron tener estructura de significado. Hoy los embeddings salen de modelos transformer completos, y representan frases y documentos enteros, no solo palabras.

## 5. La aritmética del significado

Una consecuencia llamativa es que las **relaciones** quedan codificadas como **direcciones** en el espacio. La demostración clásica es esta:

```text
rey − hombre + mujer ≈ reina
```

Restar "hombre" quita la parte "masculino", sumar "mujer" agrega "femenino", y lo que queda es un punto cercano a "reina". El ejemplo del tema lo muestra, con vectores armados a mano para que se entienda la geometría:

```bash
python3 ejemplos/embeddings_juguete.py
```

```text
== 2. Aritmética de significados: rey - hombre + mujer ==
  palabra más cercana: reina
```

En los modelos reales esto funciona de manera aproximada y con ruido, no exacta.

## 6. Para qué se usan

| Uso | Cómo funciona |
|---|---|
| **Búsqueda semántica** | Los documentos y la consulta se convierten en vectores y se devuelven los documentos más cercanos. Encuentra "restablecer la clave" cuando buscás "olvidé mi contraseña", aunque no compartan palabras |
| **RAG** | La búsqueda semántica trae los fragmentos relevantes para ponerlos en el contexto del modelo |
| **Agrupar y clasificar** | Los puntos cercanos forman grupos temáticos |
| **Recomendar** | Se ofrece lo más cercano a lo que le gustó a la persona |
| **Detectar duplicados** | Dos textos casi iguales tienen vectores casi iguales |

## 7. Los embeddings dentro de un LLM

Cuando un LLM procesa texto, el primer paso después de tokenizar es convertir cada token en su embedding. Todo el cálculo posterior (la atención, las capas) opera sobre esos vectores. Además existen **modelos de embeddings** dedicados, más chicos, que no generan texto: solo producen vectores para buscar y comparar.

## 8. Bases de datos de vectores

Si tenés miles o millones de vectores, comparar cada uno con la consulta resulta lento. Las **bases de vectores** (FAISS, pgvector y servicios dedicados) usan índices que encuentran los vecinos más cercanos de forma aproximada y rápida. Para pocos documentos, alcanza con una lista y un bucle.

## 9. Qué conviene recordar

1. Un embedding es un punto en un mapa de significado, y la cercanía equivale a parecido.
2. Se compara con el coseno, no palabra por palabra.
3. Resuelve lo que la búsqueda por palabras no puede: sinónimos y paráfrasis.
4. No es perfecto: puede traer algo parecido pero equivocado, así que conviene mirar siempre lo recuperado.
5. Los embeddings de modelos distintos no se pueden mezclar, porque cada modelo tiene su propio espacio.

## Para seguir

El tema *Contexto* explica qué ve el modelo en cada llamada y por qué no tiene memoria. Más adelante, el tema *RAG* usa embeddings para traer al contexto solo lo relevante.

## Ver también
- [RAG](../rag/README.md)
- [LLM](../llm/README.md)
- [Contexto](../contexto/README.md)
- [Tokens y tokenización](../tokens/README.md)
