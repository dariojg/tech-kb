# Agente y harness: conceptos

"Agente" es una de las palabras más usadas y menos precisas del campo. Este documento fija qué significa, separa tres términos que se confunden (modelo, harness y agente), explica el bucle que hace funcionar a un agente y ayuda a decidir cuánta autonomía darle y cuándo no hace falta un agente en absoluto.

## 1. Tres palabras que se confunden

| Término | Qué es | Analogía |
|---|---|---|
| **Modelo** | La red neuronal entrenada: recibe texto y devuelve texto | El cerebro de una persona |
| **Harness** | El programa que rodea al modelo | La persona con su oficina, sus herramientas, sus reglas y su cuaderno |
| **Agente** | El modelo y el harness funcionando en un bucle hacia un objetivo | La persona *trabajando* en una tarea |

El modelo **por sí solo** no puede tocar nada, no recuerda y responde una única vez. Todo lo que hace de un chat un **agente** (leer archivos, ejecutar cosas, corregirse, seguir hasta terminar) lo aporta el harness.

*Harness* significa literalmente "arnés", lo que sujeta al caballo para que tire de un carro. El modelo aporta la fuerza y el harness aporta la dirección y las correas.

## 2. Qué hace un harness

Un harness cumple seis funciones:

![El harness recibe el objetivo, conversa con el modelo y ejecuta lo que el modelo pide sobre el mundo real, de donde recibe los resultados](diagramas/harness.png)

1. **Armar el contexto.** El modelo no tiene memoria, así que el harness decide qué texto le muestra en cada vuelta (instrucciones, historial, archivos, resultados), y lo recorta o lo resume cuando se llena.
2. **Ofrecer herramientas.** Le describe al modelo qué puede pedir (el tema *Uso de herramientas* lo explica).
3. **Ejecutar.** Cuando el modelo pide una herramienta, el harness la corre de verdad.
4. **Aplicar permisos.** Decide qué se ejecuta solo, qué requiere aprobación y qué se bloquea. **El modelo no puede saltearse esto**, porque no es él quien ejecuta.
5. **Repetir el bucle.** Devuelve el resultado al modelo y empieza otra vuelta, hasta que el modelo responde sin pedir más herramientas o se alcanza un límite.
6. **Recordar.** Guarda notas e instrucciones persistentes en archivos y las vuelve a poner en el contexto en sesiones futuras.

## 3. El bucle del agente

El corazón de un agente es un ciclo que se repite:

![Bucle del agente: se arma el contexto, el modelo responde con un texto final o con un pedido de herramienta; si hay pedido, el harness verifica permisos, ejecuta o bloquea, agrega el resultado al contexto y vuelve a empezar](diagramas/bucle.png)

El ciclo atraviesa tres fases típicas: **reunir información, actuar y verificar el resultado**. Si algo falló, vuelve a empezar.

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

El "modelo" del ejemplo es falso, con reglas fijas, pero el harness es real: el modelo pidió borrar, el harness lo bloqueó y el archivo sigue ahí. Esa frontera entre *pedir* y *hacer* es la idea central del tema.

## 4. Anatomía de un harness real

Un harness completo tiene más piezas que las seis funciones básicas:

| Pieza | Qué es | Para qué sirve |
|---|---|---|
| **Prompt del sistema** | Las instrucciones base del agente | Definir el rol, las reglas, el tono y el formato |
| **Herramientas** | Las funciones que el modelo puede pedir | Leer, escribir, buscar, ejecutar, consultar |
| **Gestión del contexto** | Recortar, resumir, cargar bajo demanda | No llenar la ventana |
| **Permisos** | Reglas sobre qué se ejecuta solo | Dar seguridad y control |
| **Memoria persistente** | Archivos de instrucciones y de notas | Que el conocimiento sobreviva entre sesiones |
| **Ganchos (hooks)** | Código propio que corre en momentos fijos | Ofrecer garantías determinísticas |
| **Subagentes** | Agentes con contexto propio | Hacer tareas largas sin ensuciar el agente principal |
| **Límites** | Máximo de pasos, de tiempo y de costo | Evitar bucles sin fin y gastos |
| **Registro** | Qué se pidió y qué se hizo | Auditar y depurar |

Los conceptos de *Claude Code* muestran cada una de estas piezas con configuración real: permisos, hooks, skills, subagentes, archivos de instrucciones y modo no interactivo.

## 5. Por qué el harness pesa tanto

El **mismo modelo** puede rendir de forma muy distinta según el harness que lo rodee:

- Si el harness le muestra mal el contexto (archivos equivocados, historial recortado sin criterio), el modelo razona sobre información pobre.
- Si las descripciones de las herramientas son ambiguas, el modelo las usa mal.
- Si el harness no verifica los resultados, los errores chicos se acumulan.
- Si no hay límites, el agente puede dar vueltas sin fin y gastar de más.

Por eso, cuando un agente falla, hay que hacerse dos preguntas. La primera es si el modelo razonó mal. La segunda es si al harness le faltó algo: información, una herramienta o una verificación. En la práctica, muchas mejoras vienen de mejorar el harness sin tocar el modelo.

## 6. Autonomía: cuánto dejarle hacer solo

La autonomía no es una cuestión de todo o nada. Un agente se ubica en un espectro:

| Nivel | Ejemplo | Quién decide |
|---|---|---|
| **Sugiere** | Propone un plan o un texto | La persona hace todo |
| **Actúa con aprobación** | Pide permiso antes de cada acción | La persona aprueba cada paso |
| **Actúa dentro de límites** | Corre solo lo permitido y pregunta por lo demás | Unas reglas definidas de antemano |
| **Es autónomo** | Ejecuta de principio a fin | El agente, con supervisión posterior |

El nivel se elige según tres factores: **el riesgo** (qué pasa si se equivoca), **la reversibilidad** (si se puede deshacer) y **el costo del error**. Lo reversible y barato se puede automatizar. Lo irreversible o caro conserva a una persona en el medio.

## 7. Flujo o agente: no todo necesita autonomía

Una distinción útil, que propone Anthropic en *Building effective agents*, es la que separa un flujo de un agente:

- Un **flujo** (*workflow*) tiene los pasos **definidos de antemano** en código: primero A, luego B, luego C. Es predecible, barato y fácil de depurar.
- Un **agente** deja que **el modelo decida** los pasos en cada vuelta. Es flexible, pero más caro, más lento y menos predecible.

La recomendación es **empezar por lo más simple**: un solo pedido bien escrito. Si no alcanza, una cadena fija de pedidos. Recién después, un agente. Usar un agente donde alcanzaba con un flujo agrega costo y fallas sin ningún beneficio.

Los patrones de flujo más frecuentes son encadenar pasos, enrutar según el tipo de pedido, repartir el trabajo en paralelo y reunir los resultados, hacer que un modelo genere y otro critique, y usar un orquestador que reparte tareas a especialistas.

## 8. En una frase cada uno

- Un **agente** es un modelo, más herramientas, más un bucle, más un objetivo.
- Un **harness** es todo lo que no es el modelo: contexto, herramientas, permisos, memoria y límites.
- La inteligencia del sistema está repartida: el modelo razona y el harness organiza y protege.

## 9. Qué conviene recordar

1. El modelo pide y el harness ejecuta. En esa frontera viven los permisos.
2. El bucle (contexto, pedido, ejecución, resultado, contexto) es el corazón de un agente.
3. El harness decide qué ve el modelo, y buena parte del rendimiento depende de eso.
4. Los límites son obligatorios: máximo de pasos, permisos y aprobación humana para lo sensible.
5. Conviene probar primero la solución más simple: un flujo antes que un agente.

## Para seguir

Para ver un harness real y configurable, el tema *Claude Code*. Para el debate sobre hasta dónde pueden llegar estos sistemas, el tema *IA general*.

## Ver también
- [Contexto](../contexto/README.md)
- [Uso de herramientas (tool use)](../tool-use/README.md)
- [Los conceptos de Claude Code](../../agentes/claude-code/conceptos.md)
- [Claude Code](../../agentes/claude-code/README.md)
- [IA general (AGI)](../ia-general/README.md)
