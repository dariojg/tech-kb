# Contexto · Práctica

## 1. Ver el crecimiento
```bash
python3 ejemplos/simulador_contexto.py
```
1. ¿Cuántos tokens envía el turno 5 comparado con el 1?
2. En `turnos`, agregá cinco turnos más. ¿Cómo evoluciona la columna "acumulado"?
3. Cambiá `VENTANA` a 300. ¿En qué turno se llenaría?

## 2. Demostrar que el modelo no recuerda
Abrí un chat nuevo.
1. Decile: `Mi color favorito es el verde. Recordalo.`
2. Preguntale: `¿Cuál es mi color favorito?` (responde bien: está en el contexto).
3. Abrí **otro chat nuevo** y hacé la misma pregunta.
**Para pensar:** ¿dónde estaba la información en el paso 2? ¿Por qué no está en el paso 3?

## 3. El experimento de "perdido en el medio"
Armá un texto largo (pegá un artículo de unas 2 páginas). En tres versiones, escondé una frase rara (por ejemplo: "El código secreto es 4417") **al principio, en el medio y al final**, y preguntá en un chat nuevo: `¿Cuál es el código secreto?`
1. ¿Encuentra los tres casos?
2. Probá con un texto aún más largo.
**Para pensar:** ¿qué implica esto para pegar documentos enteros en una consulta?

## 4. Resumir para ahorrar
En una conversación larga tuya:
1. Pedile: `Resumí lo decidido hasta ahora en diez líneas.`
2. Abrí un chat nuevo y pegá solo ese resumen más tu próxima pregunta.
**Para pensar:** ¿qué se perdió y qué se ganó?

## 5. Diseñá una memoria
Elegí un asistente que te gustaría tener (por ejemplo, uno que conozca tus proyectos). Respondé:
1. ¿Qué información tendría que "recordar" entre sesiones?
2. ¿Dónde la guardarías (un archivo, notas)?
3. ¿Cómo la volverías a poner en el contexto cada vez, sin llenarlo?

## Autoevaluación
1. ¿Por qué un modelo no recuerda nada entre llamadas?
2. ¿Qué incluye el contexto?
3. ¿Por qué entrada y salida compiten por la ventana?
4. ¿Por qué el costo de una conversación crece más rápido que el número de turnos?
5. ¿Qué es "perdido en el medio"?
6. Nombrá tres estrategias para administrar el contexto.
7. ¿Qué significa que la memoria es una decisión de diseño?

<details><summary>Pistas</summary>

1. Sus parámetros no cambian; la app le reenvía el historial.
2. Sistema, mensajes anteriores, documentos, resultados de herramientas y la respuesta en curso.
3. Comparten el mismo límite de tokens.
4. Cada turno reenvía todo lo anterior.
5. Usa peor la información que está en medio de un contexto largo.
6. Empezar de cero, resumir, recortar, RAG, memoria externa, delegar.
7. Alguien debe escribirlo en algún lado y volver a ponerlo en el contexto.
</details>
