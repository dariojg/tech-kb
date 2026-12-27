# Problemas conocidos de la API de Gemini

## Tutoriales de la API anterior
`generateContent`, `candidates`, `usageMetadata` no aparecen en la documentación actual, centrada en Interactions. Verificá qué soporta tu SDK.

## 401 con una clave recién creada
Esperá cerca de un minuto y reintentá.

## Datos en el nivel gratuito
El contenido del nivel gratuito figura como usado para mejorar productos. No lo uses con datos confidenciales o de terceros.

## Modelos que cambian o se dan de baja
La documentación registra reenrutamientos entre modelos. Revisá la página de modelos con frecuencia.

## Alias que cambian solos
`gemini-flash-latest` apunta a distintos modelos con el tiempo y altera costos y resultados.

## Límites por proyecto, no por clave
Crear otra clave en el mismo proyecto no aumenta tu cuota.

## Ruta compatible en beta
Puede no soportar todo lo que la API nativa.

## Reenviar herramientas
En la API nativa, las declaraciones de herramientas no se conservan: enviálas en cada llamada.
