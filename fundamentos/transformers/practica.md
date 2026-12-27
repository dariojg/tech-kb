# Transformers · Práctica

## 1. Leer una matriz de atención
```bash
python3 ejemplos/atencion.py
```
1. En la parte 1, ¿a qué token le presta más atención "gato"? ¿Por qué creés que es así con estos vectores?
2. ¿Qué suma cada fila? ¿Por qué?
3. En la parte 2 (causal), ¿por qué la fila de "el" es `1.00 0 0 0`?

## 2. Cambiar la consulta
En la parte 3, modificá `WQ` para que el **objeto** ("pescado") busque al **verbo** en lugar de a sí mismo.
1. Ajustá la fila del objeto en `WQ` para que su consulta apunte a la dimensión verbo.
2. ¿Cómo cambia la fila de "pescado" en la matriz?

## 3. Agregar una palabra
Sumá un token `"rápido"` con su vector (por ejemplo `[0.0, 0.2, 0.0, 0.0]`) a `TOKENS` y `EMB`.
1. ¿Cómo se redistribuye la atención de las demás palabras?
2. ¿Qué pasa con la longitud de la matriz? Contá los pares de tokens a comparar y relacionalo con el costo cuadrático.

## 4. Contar el costo
1. Un texto de 1.000 tokens requiere 1.000×1.000 comparaciones de atención por cabeza y por capa. ¿Cuántas son con 8.000 tokens?
2. ¿Cuántas veces más es?

<details><summary>Respuesta</summary>8.000² = 64 M contra 1 M: 64 veces más (8² = 64).</details>

## 5. Explicalo sin fórmulas
Escribí un párrafo explicando a alguien sin formación técnica cómo decide un transformer a qué palabras "prestar atención", usando tu propia analogía (distinta de la biblioteca). Tiene que incluir: consulta, clave, valor y mezcla ponderada.

## Autoevaluación
1. ¿Qué dos problemas tenían las redes recurrentes?
2. ¿Qué representan Q, K y V?
3. ¿Para qué sirve el softmax en la atención?
4. ¿Qué hace la máscara causal y por qué es necesaria al entrenar?
5. ¿Por qué se necesita codificación posicional?
6. ¿Qué hace cada pieza de un bloque: atención, MLP, conexión residual?
7. ¿Por qué mirar todo contra todo es costoso?
8. ¿Qué es el KV cache y qué problema resuelve?
9. ¿Qué diferencia hay entre una arquitectura solo decodificador y una solo codificador?

<details><summary>Pistas</summary>

1. Lentitud (no se paralelizan) y olvido de lo lejano.
2. Lo que busco, de qué trato, qué aporto.
3. Convertir puntajes en porcentajes que suman 100 %.
4. Impide mirar tokens futuros; si no, haría trampa al predecir.
5. La atención no distingue el orden.
6. Comunicación entre tokens; cómputo por token; mantener el flujo de información.
7. El trabajo crece con el cuadrado de la longitud.
8. Guarda K y V de tokens previos para no recalcularlos al generar.
9. Mira solo hacia atrás (genera) contra mirar a ambos lados (entiende).
</details>
