# Prompting · Práctica

## 1. De vago a preciso
Tomá una tarea tuya real (por ejemplo, "escribir la descripción de un proyecto").
1. Escribí el prompt vago en una línea.
2. Reescribilo con las seis piezas de la anatomía (rol, tarea, material, reglas, formato, ejemplos).
3. Probá ambos en un chat. ¿Qué cambió en el resultado?

## 2. Ejemplos o reglas
Pedí la misma clasificación de comentarios de dos maneras:
1. Solo con instrucciones en prosa.
2. Con dos ejemplos entrada → salida (usá `ejemplos/armar_prompt.py` como modelo).
Compará la consistencia del formato en 5 casos distintos.

## 3. Mostrar el razonamiento
Probá este problema con y sin "resolvé paso a paso":
> Una librería vende cuadernos a $450 y lapiceras a $120. Si compro 3 cuadernos y 5 lapiceras y pago con $2000, ¿cuánto vuelto recibo?

1. ¿Cambia la respuesta? ¿Y la confiabilidad al repetirlo varias veces?
2. **Para pensar:** ¿por qué escribir los pasos ayuda a un modelo que genera token a token?

## 4. Darle una salida honesta
Preguntale algo que no puede saber (el nombre de tu primer profesor) con y sin la regla "si no tenés información, decí 'no lo sé'". ¿Qué cambia?

## 5. Encadenar
Armá un flujo de tres pedidos para una tarea compleja (por ejemplo, convertir una entrevista en un informe): extraer → organizar → redactar. Compará con hacerlo todo en un solo pedido.

## 6. Iterar con evidencia
Elegí un prompt que uses seguido. Probalo con cinco entradas distintas, anotá cuántas salen bien, mejoralo y volvé a probar. ¿Cuánto subió?

## Autoevaluación
1. ¿Por qué un prompt vago produce resultados genéricos?
2. ¿Qué va en `system` y qué en `user`?
3. ¿Qué ventaja tiene delimitar el material?
4. ¿Por qué ayudan los ejemplos? ¿Qué riesgo tienen?
5. ¿Por qué pedir razonamiento paso a paso mejora ciertos resultados?
6. ¿Por qué un prompt que funcionó una vez no está validado?

<details><summary>Pistas</summary>

1. Hay muchas continuaciones plausibles y sale la más promedio.
2. Lo fijo en system; lo variable en user.
3. Evita mezclar instrucciones con datos.
4. Fijan formato y criterio; ocupan contexto y se copia su forma.
5. Los pasos escritos quedan en el contexto y se usan para seguir.
6. El muestreo introduce variación; hay que probar varios casos.
</details>
