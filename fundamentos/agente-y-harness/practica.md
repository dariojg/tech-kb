# Agente y harness · Práctica

## 1. Seguir el bucle
```bash
python3 ejemplos/mini_agente.py
```
1. Marcá en la salida qué decide el "modelo" y qué decide el harness.
2. ¿Por qué el archivo sigue existiendo aunque el modelo pidió borrarlo?
3. Cambiá `PROHIBIDAS` y `PERMITIDAS` para que `borrar_archivo` se pueda ejecutar. ¿Qué cambia?

## 2. Agregar un límite
El agente tiene `max_pasos`. Bajalo a `1` y volvé a ejecutarlo.
1. ¿Qué mensaje aparece y por qué existe ese límite?
2. **Para pensar:** ¿qué pasaría sin él si el modelo nunca respondiera?

## 3. Agregar una herramienta nueva
Sumá `listar_carpeta(ruta)` al diccionario `HERRAMIENTAS` y a `PERMITIDAS`. Modificá `modelo_falso` para usarla antes de leer el archivo. Verificá que se ejecuta.

## 4. Modo "aprobación humana"
Agregá una tercera categoría `REQUIERE_APROBACION` y, en `revisar_permiso`, hacé que el programa pregunte `¿Permitís esta acción? (s/n)` con `input()` antes de ejecutar.
**Para pensar:** ¿en qué casos de tu trabajo pondrías la aprobación en cada acción y en cuáles no?

## 5. Flujo o agente
Para cada tarea, decidí si alcanza un pedido simple, un flujo fijo o hace falta un agente, y justificá:
1. Resumir un PDF en cinco líneas.
2. Cada mañana: leer tu correo, clasificarlo y armar una lista de pendientes.
3. Investigar un tema desconocido en la web hasta tener una respuesta fundamentada.
4. Pasar 50 facturas a una tabla con campos fijos.

<details><summary>Respuestas</summary>1) pedido simple. 2) flujo fijo. 3) agente (los pasos dependen de lo que va encontrando). 4) flujo fijo, repetido.</details>

## 6. Diseñar un agente en papel
Elegí un problema de tu práctica y completá:
1. **Objetivo** del agente.
2. **Herramientas** (máximo cuatro).
3. **Permisos:** qué corre solo, qué pregunta, qué queda prohibido.
4. **Contexto:** qué información necesita ver siempre y cuál bajo demanda.
5. **Límites:** pasos máximos, qué lo detiene.
6. **Dónde interviene una persona.**

## Autoevaluación
1. ¿Qué diferencia hay entre modelo, harness y agente?
2. Nombrá las funciones de un harness.
3. ¿Por qué el modelo no puede saltearse los permisos?
4. Describí el bucle de un agente.
5. ¿Por qué el mismo modelo puede rendir distinto con harness distintos?
6. ¿Qué criterios usás para decidir cuánta autonomía darle?
7. ¿Cuándo conviene un flujo y cuándo un agente?

<details><summary>Pistas</summary>

1. Cerebro; todo lo que lo rodea; ambos trabajando en bucle.
2. Contexto, herramientas, ejecución, permisos, bucle, memoria.
3. Porque no es el modelo quien ejecuta.
4. Contexto → modelo → pedido → permisos → ejecución → resultado → contexto.
5. Cambia lo que ve, las herramientas y las verificaciones.
6. Riesgo, reversibilidad y costo del error.
7. Flujo si los pasos se conocen; agente si dependen de lo que se va encontrando.
</details>
