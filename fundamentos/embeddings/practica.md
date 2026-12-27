# Embeddings · Práctica

## 1. Geometría con tus manos
```bash
python3 ejemplos/embeddings_juguete.py
```
1. ¿Por qué `coseno(rey, perro)` da 0?
2. Agregá a `V` una palabra nueva, "príncipe" `[0, 1, 1, 0]`. ¿Qué palabra es la más cercana a `reina - mujer + hombre`?
3. Agregá "lobo" con `[1, 0, 0, 0]`. ¿Cuánto da `coseno(lobo, perro)`?

## 2. Ver el límite de la búsqueda por palabras
En la parte 3 del script, la consulta "olvidé mi contraseña" no encuentra el documento sobre "clave de acceso".
1. Agregá tres documentos más con sinónimos.
2. Probá consultas con palabras que **no** estén en ningún documento.
3. **Para pensar:** ¿qué necesitaría una representación para encontrar el documento correcto?

## 3. Armá tu propio espacio
Elegí 8 elementos de tu área (por ejemplo, tipos de proyecto de diseño). Definí 3 dimensiones con nombre (por ejemplo: `digital`, `físico`, `escala`) y asignales valores 0-1 a mano.
1. Calculá con el script cuáles quedan más cerca.
2. ¿El resultado coincide con tu intuición? Si no, ¿qué dimensión te faltó?

## 4. Con un modelo real (opcional)
```bash
pip install sentence-transformers
```
```python
from sentence_transformers import SentenceTransformer, util
m = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
frases = ["olvidé mi contraseña", "restablecer la clave de acceso", "recetas de cocina"]
v = m.encode(frases)
print(util.cos_sim(v[0], v[1:]))
```
¿Qué par queda más cerca? Compará con el resultado de la bolsa de palabras.

## Autoevaluación
1. ¿Por qué no sirve usar el ID del token como representación del significado?
2. ¿Qué mide la similitud coseno y por qué se usa en lugar de la distancia?
3. ¿Qué ventaja tiene la búsqueda por embeddings sobre la búsqueda por palabras?
4. ¿Quién decide qué significa cada dimensión de un embedding?
5. ¿Por qué no se pueden mezclar embeddings de modelos distintos?

<details><summary>Pistas</summary>

1. El ID es arbitrario: no refleja parecido.
2. El ángulo: importa hacia dónde apunta, no el largo.
3. Encuentra sinónimos y paráfrasis.
4. Nadie: las aprende el modelo.
5. Cada modelo aprende su propio espacio.
</details>
