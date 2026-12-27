# Embeddings · Trampas comunes

| Situación | Qué pasa | Qué hacer |
|---|---|---|
| Mezclar vectores de dos modelos | los espacios no son compatibles; las distancias no significan nada | usar siempre el mismo modelo para indexar y consultar; si lo cambiás, reindexar todo |
| Confiar en que "lo más cercano" es la respuesta | puede ser parecido pero irrelevante | revisar lo recuperado y poner un umbral mínimo de similitud |
| Documentos larguísimos en un solo vector | el vector promedia todo y pierde detalle | partir en fragmentos (ver *RAG*) |
| Textos en un idioma que el modelo cubre mal | similitudes poco fiables | elegir un modelo multilingüe y probar con ejemplos propios |
| Datos que cambian | el índice queda desactualizado | reindexar lo modificado |
| Datos sensibles | enviar textos a un servicio externo para embeberlos es compartirlos | usar un modelo local si los datos no pueden salir |

## Ver también
- [RAG](../rag/README.md)
