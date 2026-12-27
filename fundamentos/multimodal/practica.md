# Multimodal · Práctica

## 1. Mirar la imagen como números
```bash
python3 ejemplos/imagen_como_numeros.py
```
1. ¿Cuántos números tiene la imagen? ¿Y cuántos parches de 4×4?
2. Cambiá `IMAGEN` por tu propio dibujo de 12×12 con `#` y `.`.
3. Cambiá `parche` a 3 y a 6. ¿Cuántos parches hay? ¿Qué pasa con el tamaño de cada uno?

## 2. Recorrer la difusión
En la parte 3 del script, cambiá la lista de niveles de ruido `(0.0, 0.5, 0.85, 1.0)` por `(0.2, 0.4, 0.6, 0.8)`.
1. ¿A partir de qué nivel ya no se reconoce la forma?
2. **Para pensar:** si tuvieras que "quitar el ruido" un paso, ¿qué tendrías que saber de la imagen original?

## 3. Probar un modelo de visión
Subí a un chat con visión una imagen con texto chico y otra con varios objetos.
1. Pedile que transcriba el texto. ¿Qué errores comete?
2. Pedile que cuente los objetos. ¿Acierta?
3. Preguntale por algo que **no** está en la imagen. ¿Lo inventa?

## 4. Controlar la repetibilidad (si tu generador de imágenes tiene semilla)
1. Generá una imagen con una semilla fija y un pedido.
2. Repetí con la misma semilla: ¿sale igual?
3. Cambiá una sola palabra del pedido con la misma semilla. ¿Cuánto cambia?

## 5. Escribir un pedido de imagen
Para una imagen que necesitás en tu práctica, escribí el pedido con: sujeto, estilo, composición, luz, formato y qué evitar. Generá 3 variantes cambiando solo un elemento y compará.

## 6. Pensar el uso responsable
Elegí un uso real de generación de imágenes en tu práctica y respondé:
1. ¿Qué datos o estilos de terceros pueden estar implicados?
2. ¿Qué podría malinterpretarse o usarse de forma engañosa?
3. ¿Cómo dejarías claro que es contenido generado?

## Autoevaluación
1. ¿Cómo se convierte una imagen en algo que procese un transformer?
2. ¿Qué logra CLIP y para qué sirve?
3. ¿Qué relación hay entre una imagen y el contexto de un modelo?
4. ¿Qué hace el camino hacia adelante en difusión? ¿Qué aprende la red?
5. ¿Cómo se genera una imagen a partir de ruido?
6. ¿Para qué sirve la semilla?
7. ¿Qué riesgos tiene confiar en lo que un modelo dice que ve?

<details><summary>Pistas</summary>

1. Se corta en parches y cada uno se trata como un token.
2. Acerca imágenes y sus descripciones en un mismo espacio; búsqueda, clasificación y guía de generación.
3. Ocupa tokens de contexto.
4. Agrega ruido; aprende a quitarlo paso a paso.
5. Repitiendo decenas de pasos de quitar ruido, guiados por el texto.
6. Fijar el ruido inicial para repetir resultados.
7. Puede fallar en detalles y alucinar contenido.
</details>
