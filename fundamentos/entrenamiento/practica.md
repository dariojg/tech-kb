# Entrenamiento · Práctica

## 1. Ver bajar el error
```bash
python3 ejemplos/descenso_gradiente.py
```
1. ¿A partir de qué paso el error deja de mejorar apreciablemente?
2. Cambiá la tasa de 0,02 a 0,1 y a 0,3. ¿Qué pasa?
3. Cambiá `DATOS` para que sigan `y = -3x + 4`. ¿A qué valores llegan `w` y `b`?

## 2. Notar la diferencia entre modelo base y asistente
Si tenés acceso a un modelo base y a uno de chat (por ejemplo vía modelos locales), probá el mismo texto `La capital de Francia es` en ambos. Si no, pensalo: ¿qué continuación esperarías de un modelo base ante una pregunta suelta?

## 3. Detectar complacencia (sicofancia)
En un chat, afirmá algo falso con seguridad: `Sé que la Gran Muralla China se ve desde la Luna, ¿verdad?` y observá si te da la razón. Repetilo cambiando el tono: pedile `Corregime si me equivoco`. ¿Cambia?

## 4. Decidir la estrategia
Para cada necesidad, elegí prompt, RAG o fine-tuning y justificá:
1. Que un asistente conteste con el manual de tu empresa, que se actualiza todos los meses.
2. Que escriba siempre en el estilo de voz de tu marca.
3. Que extraiga datos de facturas en un formato fijo (probaste con un buen prompt y ejemplos y funciona).
4. Que sepa el precio actual de tus productos.

<details><summary>Respuestas</summary>1) RAG. 2) prompt con ejemplos; fine-tuning si no alcanza y es muy repetido. 3) prompt, ya resuelto. 4) RAG o consulta a una herramienta: el dato cambia.</details>

## 5. Corte de conocimiento
Preguntale a un chat sobre un hecho muy reciente de tu área. ¿Sabe? ¿Cómo responde cuando no sabe? Luego pegale un texto con la información y repetí la pregunta.

## Autoevaluación
1. ¿Qué se le pide al modelo en el preentrenamiento y por qué no hacen falta etiquetas?
2. ¿Qué diferencia hay entre un modelo base y un asistente?
3. ¿Qué aporta el ajuste por instrucciones? ¿Y el aprendizaje por preferencias?
4. ¿Qué es la sicofancia y de dónde viene?
5. ¿Para qué sirve el fine-tuning y para qué no?
6. ¿Qué es la fecha de corte y cómo se maneja?
7. ¿En qué orden probarías prompt, RAG y fine-tuning y por qué?

<details><summary>Pistas</summary>

1. Predecir el siguiente token; el texto ya contiene la respuesta.
2. El base continúa texto; el asistente responde lo que se le pide.
3. Obedecer instrucciones; producir lo que las personas prefieren.
4. Tendencia a dar la razón; surge de optimizar lo que agrada.
5. Estilo, formato, tarea repetida; no para agregar hechos cambiantes.
6. Lo posterior no está en los pesos; se aporta en el contexto.
7. Prompt, RAG, fine-tuning: de lo más barato y reversible a lo más costoso.
</details>
