# Agente y harness · Conceptos

## 1. Tres palabras que se confunden

| Término | Qué es | Analogía |
|---|---|---|
| **Modelo** | la red neuronal entrenada; recibe texto y devuelve texto | el cerebro de una persona |
| **Harness** | el programa que rodea al modelo | la persona con su oficina, herramientas, reglas y cuaderno |
| **Agente** | modelo + harness funcionando en bucle hacia un objetivo | la persona *trabajando* en una tarea |

El modelo **por sí solo** no puede tocar nada, no recuerda, y responde una sola vez. Todo lo que hace de un chat un **agente** (leer archivos, ejecutar cosas, corregirse, seguir hasta terminar) lo aporta el harness.

> *Harness* significa literalmente "arnés": lo que sujeta al caballo para que trabaje con un carro. El modelo aporta la fuerza; el harness, la dirección y las correas.

## 2. Qué hace un harness (las seis funciones)

```text
                    ┌─────────────── HARNESS ───────────────┐
 tu objetivo ─────▶ │ 1. ARMAR EL CONTEXTO (qué ve el modelo)│
                    │ 2. OFRECER HERRAMIENTAS                │
                    │ 3. EJECUTAR lo que el modelo pide      │ ──▶ mundo real
                    │ 4. APLICAR PERMISOS y reglas           │ ◀── resultados
                    │ 5. REPETIR el bucle                    │
                    │ 6. RECORDAR (memoria fuera del modelo) │
                    └───────────────▲────────────────────────┘
                                    │ pide / responde
                                  MODELO
```

1. **Armar el contexto.** El modelo no tiene memoria (*Contexto*): el harness decide qué texto le muestra en cada vuelta (instrucciones, historial, archivos, resultados) y lo recorta o resume cuando se llena.
2. **Ofrecer herramientas.** Describe al modelo qué puede pedir (*Uso de herramientas (tool use)*).
3. **Ejecutar.** Cuando el modelo pide una herramienta, el harness la corre de verdad.
4. **Aplicar permisos.** Decide qué se ejecuta solo, qué requiere aprobación y qué se bloquea. **El modelo no puede saltearse esto**, porque no es él quien ejecuta.
5. **Repetir el bucle.** Devuelve el resultado al modelo y vuelve a empezar hasta que el modelo responde sin pedir más herramientas, o se alcanza un límite.
6. **Recordar.** Guarda notas e instrucciones persistentes en archivos y las reinyecta en sesiones futuras.

## 3. El bucle del agente

```text
repetir:
    1. el harness arma el contexto y se lo manda al modelo
    2. el modelo responde: (a) un texto final, o (b) un pedido de herramienta
    3. si es (a) → terminar y entregar
    4. si es (b) → el harness verifica permisos
         ├─ no permitido → le informa al modelo "bloqueado"
         └─ permitido    → ejecuta y obtiene el resultado
    5. el resultado se agrega al contexto
hasta terminar o llegar al límite de pasos
```
Las tres fases típicas que atraviesa: **reunir información → actuar → verificar el resultado**, y vuelta a empezar si algo falló.

### Verlo funcionando
```bash
python3 ejemplos/mini_agente.py
```
```text
[paso 1] MODELO pide: leer_archivo({"ruta": "/tmp/….txt"})
          HARNESS: ejecuta -> 51 caracteres
[paso 2] MODELO pide: borrar_archivo({"ruta": "/tmp/….txt"})
          HARNESS: NO ejecuta (bloqueada por permisos)
[paso 3] MODELO responde: Leí el archivo. Intenté borrarlo pero el harness me lo impidió.
El archivo sigue existiendo: True
```
El "modelo" del ejemplo es falso (reglas fijas), pero el harness es real: **pidió borrar, el harness lo bloqueó, y el archivo sigue ahí.** Esa frontera entre *pedir* y *hacer* es la idea central del tema.

## 4. Anatomía de un harness real

| Pieza | Qué es | Para qué sirve |
|---|---|---|
| **Prompt del sistema** | instrucciones base del agente | rol, reglas, tono, formato |
| **Herramientas** | funciones que el modelo puede pedir | leer, escribir, buscar, ejecutar, consultar |
| **Gestión del contexto** | recortar, resumir, cargar bajo demanda | no llenar la ventana |
| **Permisos** | reglas sobre qué se ejecuta solo | seguridad y control |
| **Memoria persistente** | archivos de instrucciones y notas | que sobreviva entre sesiones |
| **Ganchos (hooks)** | código propio en momentos fijos | garantías determinísticas |
| **Subagentes** | agentes con contexto propio | tareas largas sin ensuciar el principal |
| **Límites** | máximo de pasos, tiempo, costo | evitar bucles y gastos |
| **Registro** | qué se pidió y qué se hizo | auditar y depurar |

En los conceptos de *Claude Code* cada una de estas piezas aparece con configuración real: permisos, hooks, skills, subagentes, CLAUDE.md y modo no interactivo.

## 5. Por qué el harness pesa tanto
El **mismo modelo** puede rendir de forma muy distinta según el harness:
- Si el harness **le muestra mal el contexto** (archivos equivocados, historial recortado sin criterio), el modelo razona sobre información pobre.
- Si **sus descripciones de herramientas son ambiguas**, las usa mal (*Uso de herramientas (tool use)*).
- Si **no verifica los resultados**, errores chicos se acumulan.
- Si **no tiene límites**, puede dar vueltas sin fin y gastar.

Por eso, cuando un agente falla, hay que preguntarse **dos** cosas: ¿razonó mal el modelo?, o ¿le faltó algo al harness (información, una herramienta, una verificación)? En la práctica, muchas mejoras vienen de mejorar el harness sin tocar el modelo.

## 6. Autonomía: cuánto dejarle hacer solo
No es todo o nada. Un agente se ubica en un espectro:

| Nivel | Ejemplo | Quién decide |
|---|---|---|
| **Sugiere** | propone un plan o un texto | la persona hace todo |
| **Actúa con aprobación** | pide permiso antes de cada acción | la persona aprueba |
| **Actúa dentro de límites** | corre solo lo permitido, pregunta por lo demás | reglas previas |
| **Autónomo** | ejecuta de principio a fin | el agente, con supervisión posterior |

Cómo elegir el nivel: según **el riesgo** (¿qué pasa si se equivoca?), **la reversibilidad** (¿se puede deshacer?) y **el costo del error**. Lo reversible y barato se automatiza; lo irreversible o caro conserva a una persona en el medio.

## 7. Workflow o agente: no todo necesita autonomía
Distinción útil (Anthropic, *Building effective agents*):

- **Flujo (*workflow*):** los pasos están **definidos de antemano** en código (primero A, luego B, luego C). Predecible, barato, fácil de depurar.
- **Agente:** el **modelo decide** los pasos en cada vuelta. Flexible, pero más caro, más lento y menos predecible.

Recomendación: **empezá por lo más simple.** Un solo pedido bien escrito; si no alcanza, una cadena fija de pedidos; recién después, un agente. Usar un agente donde alcanzaba un flujo agrega costo y fallas sin beneficio.

Patrones frecuentes de flujo: encadenar pasos; enrutar según el tipo de pedido; repartir en paralelo y reunir; un modelo genera y otro critica; un orquestador reparte tareas a especialistas.

## 8. Un agente en una frase, un harness en tres líneas
- **Agente** = modelo + herramientas + bucle + objetivo.
- **Harness** = todo lo que no es el modelo: contexto, herramientas, permisos, memoria, límites.
- **La inteligencia está repartida:** el modelo razona, el harness organiza y protege.

## 9. Lo que tenés que recordar
1. **El modelo pide, el harness ejecuta.** En esa frontera viven los permisos.
2. **El bucle** (contexto → pedido → ejecución → resultado → contexto) es el corazón de un agente.
3. **El harness decide qué ve el modelo:** buena parte del rendimiento depende de eso.
4. **Los límites son obligatorios:** máximo de pasos, permisos, aprobación humana para lo sensible.
5. **Probá primero la solución más simple:** flujo antes que agente.

## Para seguir
Para ver un harness real y configurable: *Claude Code*. Para el debate sobre hasta dónde pueden llegar estos sistemas: *IA general (AGI)*.

## Ver también
- [Contexto](../contexto/README.md)
- [Uso de herramientas (tool use)](../tool-use/README.md)
- [Los conceptos de Claude Code](../../agentes/claude-code/conceptos.md)
- [Claude Code](../../agentes/claude-code/README.md)
- [IA general (AGI)](../ia-general/README.md)
