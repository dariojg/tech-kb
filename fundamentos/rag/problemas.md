# RAG · Trampas comunes

| Síntoma | Causa probable | Qué hacer |
|---|---|---|
| Responde algo que no está en tus documentos | falló la recuperación o el prompt no le exige ceñirse a la información | revisar los fragmentos traídos; reforzar el prompt y permitir "no lo sé" |
| No encuentra algo que sí está | las palabras difieren o el fragmento quedó mal cortado | búsqueda híbrida, mejorar la fragmentación, agregar sinónimos |
| Mezcla datos de documentos distintos | fragmentos sin contexto de origen | incluir título y fuente en cada fragmento |
| Datos viejos | el índice no se actualizó | definir cómo y cuándo se reindexa |
| Tablas y PDF con mala lectura | el texto extraído está desordenado | revisar la extracción antes de indexar |
| Respuesta correcta pero sin respaldo verificable | no se pide la cita | pedir que cite el fragmento y mostrarlo |
| Resultados que cambian al agregar documentos | los puntajes son relativos al conjunto | volver a evaluar con las mismas preguntas |
| Información que no todos deben ver | el índice mezcla accesos | filtrar por permisos antes de recuperar |
