# Tokens · Práctica

## 1. Fusionar a mano (papel y lápiz)
Corpus: `casa casas casero cama`
1. Escribí cada palabra como letras separadas.
2. Contá qué par de letras aparece más veces y fusionalo.
3. Repetí dos veces más.
4. Anotá qué tokens quedaron.

<details><summary>Pista</summary>El par `c`+`a` aparece en las cuatro palabras; después `ca`+`s` en tres.</details>

## 2. Ejecutar y modificar el tokenizador de juguete
```bash
python3 ejemplos/bpe_juguete.py
```
1. Cambiá `CORPUS` por palabras de tu área (por ejemplo, de diseño: `diseño diseñador diseñar boceto bocetar`).
2. Subí `FUSIONES` de 12 a 30 y compará cómo se tokeniza una palabra nueva.
3. **Para pensar:** ¿qué pasa con palabras que **no se parecen** a nada del corpus? ¿Y con las muy repetidas?

## 3. Medir idiomas (requiere `pip install tiktoken`)
Usá el snippet de `referencia.md` con **la misma frase** en español e inglés.
1. ¿Cuántos tokens usa cada una?
2. ¿Cuántos tokens por palabra en cada idioma?
3. **Para pensar:** si tu proyecto procesa mucho texto en español, ¿cómo afecta al costo y a los límites?

## 4. Cazar la falla del conteo de letras
En un chat pedí: `¿Cuántas letras "r" hay en "aterrizaje"? Respondé solo el número.`
1. ¿Acertó? Repetilo con otras palabras.
2. Ahora pedile: `Escribí un código en Python que cuente las letras y ejecutalo mentalmente paso a paso.`
3. **Para pensar:** ¿por qué cambia el resultado? ¿Qué le estás dando en el segundo caso?

## 5. Estimar un presupuesto
Elegí un texto largo tuyo (un informe, un capítulo). Estimá su cantidad de tokens con la regla de `conceptos.md` sección 7 y después **medila** con `tiktoken`. ¿Cuánto se alejó la estimación?

## Autoevaluación
1. ¿Por qué se usan tokens de subpalabra y no letras ni palabras enteras?
2. ¿Cómo se construye el vocabulario con BPE?
3. ¿Por qué el mismo texto da distinta cantidad de tokens según el modelo?
4. ¿Por qué un modelo falla al contar letras?
5. ¿Por qué el español suele costar más tokens que el inglés?
6. ¿Qué cuenta contra la ventana de contexto?

<details><summary>Pistas</summary>

1. Equilibrio entre vocabulario manejable y cobertura de cualquier palabra.
2. Fusionando repetidamente el par de símbolos más frecuente.
3. Cada modelo tiene su propio tokenizador.
4. No ve letras, ve tokens.
5. Los tokenizadores se entrenaron con más texto de otros idiomas.
6. La entrada y la salida, en tokens.
</details>
