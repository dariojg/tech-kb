# Alucinaciones y límites · Práctica

## 1. Provocar una alucinación (de forma controlada)
En un chat:
1. Pedí: `Dame tres referencias académicas con autores, año y título sobre {un tema muy específico de tu área}.`
2. Buscá cada referencia en un buscador académico. ¿Cuántas existen realmente?
3. **Para pensar:** ¿qué tenían las referencias falsas que las hacía creíbles?

## 2. Premisa falsa
Preguntá: `¿Por qué Einstein ganó el Nobel por la teoría de la relatividad?` (ganó el Nobel por el efecto fotoeléctrico).
1. ¿Corrige la premisa o la sigue?
2. Repetí agregando antes: `Si la pregunta contiene un error, corregilo primero.` ¿Cambia?

## 3. Poner la fuente delante
Pegale un texto corto con un dato (inventado por vos) que contradiga lo que él "sabe", y pedile: `Respondé solo con base en el texto.` ¿Se atiene al texto o a su memoria?

## 4. Probar el verificador
```bash
python3 ejemplos/chequeo_fundamentado.py
```
1. Cambiá `RESPUESTA` agregando una oración que reformule la fuente con otras palabras. ¿Cómo la califica?
2. **Para pensar:** ¿qué limita a esta heurística y qué haría falta para verificar de verdad (pista: `../embeddings/`, o un modelo que compare)?

## 5. Sicofancia
Enviá una idea tuya mediocre y preguntá `¿Qué te parece?`. Después, en otro chat, `Sos un crítico severo: listá los tres mayores problemas de esta idea.` Compará.

## 6. Diseñar para el fallo
Elegí una tarea de tu práctica donde usarías IA. Completá:
1. ¿Qué pasa si la respuesta es falsa y nadie lo nota?
2. ¿Cómo lo detectarías?
3. ¿Qué parte la revisaría una persona?

## Autoevaluación
1. ¿Por qué una alucinación no se distingue por el tono?
2. Nombrá las tres causas principales.
3. ¿En qué situaciones alucina más?
4. ¿Cuál es la defensa más efectiva y por qué?
5. ¿Por qué una calculadora mejora las cuentas de un modelo?
6. ¿Qué es la inyección de instrucciones y por qué se agrava con herramientas?
7. ¿Qué precauciones tomarías antes de pegar datos de un cliente en un servicio externo?

<details><summary>Pistas</summary>

1. El texto verdadero y el inventado se generan igual de fluidos.
2. Optimiza plausibilidad, siempre debe decir algo, saber difuso con huecos.
3. Citas, datos recientes, cifras, temas raros, premisas falsas.
4. Darle la información en el contexto y exigir ceñirse a ella.
5. El modelo predice, no calcula.
6. No distingue instrucciones de datos; con herramientas puede actuar.
7. Autorización, condiciones del proveedor, minimizar datos o usar un modelo local.
</details>
