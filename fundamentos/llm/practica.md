# LLM · Práctica

## 1. Mirar las probabilidades con tus manos
Ejecutá el ejemplo y respondé:
```bash
python3 ejemplos/mini_modelo.py
```
1. ¿Qué porcentaje tiene "gato" después de "el" con T=1? ¿Y con T=0,3? ¿Por qué cambia?
2. ¿Por qué distintas semillas producen textos distintos con la misma palabra de inicio?
3. ¿Qué pasa con "dragon"? ¿Qué te dice sobre lo que un modelo puede predecir?

## 2. Modificar el modelo
En `ejemplos/mini_modelo.py` cambiá `CORPUS` por unas diez frases tuyas (sobre tu tema) separadas por ` . `.
1. Ejecutalo. ¿Genera frases coherentes? ¿Cuándo no?
2. Probá con un corpus de solo dos frases. ¿Qué observás?
3. **Para pensar:** este modelo solo mira **una** palabra anterior. ¿Qué tipo de frases no podría generar bien? (pista: frases donde hace falta recordar algo de más atrás).

## 3. Ver autorregresión en un chat real
Abrí cualquier chat de IA y pedí: `Contame un cuento de cuatro líneas.`
1. Mirá cómo aparece el texto. ¿Qué pasa con la **primera** palabra elegida y las siguientes?
2. Repetí el mismo pedido tres veces. ¿Qué cambia y qué se mantiene?

## 4. Dos fuentes de información
Probá con un chat:
1. Preguntale algo que tiene que saber de memoria (una capital, una fecha histórica).
2. Preguntale algo que **no puede saber**: el nombre de tu gato, o el contenido de un archivo tuyo.
3. Pegale el dato en el mensaje y repetí la pregunta.
**Para pensar:** ¿de qué fuente salió cada respuesta correcta (parámetros o contexto)?

## 5. Explicalo con una analogía propia
Explicá la atención con **tu propia analogía** (no la de la biblioteca), usando una situación de tu área. Después revisá si tu analogía representa a la vez la "búsqueda" y la "mezcla de lo encontrado".

## Autoevaluación
1. ¿Qué es lo único que hace un LLM en cada paso?
2. ¿Por qué el texto aparece palabra por palabra?
3. ¿Qué problema resuelve la atención?
4. ¿Dónde está el conocimiento del modelo?
5. ¿Cuáles son las dos fuentes de información al responder?
6. ¿Por qué un modelo puede inventar datos con seguridad?
7. ¿Por qué dos ejecuciones del mismo pedido pueden dar respuestas distintas?
8. ¿Cómo aprendió a predecir? ¿Qué se le pedía en el preentrenamiento?

<details><summary>Pistas</summary>

1. Calcular probabilidades del siguiente token.
2. Se genera token a token, cada uno dependiendo de los anteriores.
3. Relacionar cada palabra con las relevantes (por ejemplo, a qué se refiere "él").
4. En los parámetros, de forma difusa.
5. Los parámetros y el contexto.
6. Optimiza plausibilidad, no verdad, y siempre debe producir un siguiente token.
7. El último paso elige entre probabilidades.
8. Adivinar el siguiente token en enormes cantidades de texto.
</details>
