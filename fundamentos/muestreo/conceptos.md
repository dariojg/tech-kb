# Muestreo: conceptos

Un modelo de lenguaje no entrega una respuesta: entrega una lista de probabilidades, y alguien tiene que elegir una. Ese último tramo se llama **muestreo** y es el único lugar donde interviene el azar. Este documento explica cómo funciona, qué hacen la temperatura y los filtros top-k y top-p, y cómo configurarlos según la tarea.

## 1. Qué entrega el modelo y qué falta decidir

Como se vio en el tema *LLM*, en cada paso el modelo entrega **un puntaje por cada token posible** del vocabulario. Esos puntajes se llaman **logits**. Todavía no hay ninguna elección hecha: falta convertirlos en probabilidades y elegir uno.

![Los puntajes pasan por softmax con temperatura y se convierten en probabilidades; luego se aplican filtros y finalmente se elige un token](diagramas/pipeline.png)

Cada etapa de este recorrido se explica a continuación. Las que están en amarillo son las que se pueden configurar.

## 2. Softmax: de puntajes a porcentajes

La función `softmax` toma puntajes cualesquiera y los transforma en porcentajes positivos que suman 100. Los puntajes más altos reciben mucho más porcentaje que los bajos:

| | perro | gato | loro | … |
|---|---|---|---|---|
| Puntaje | 4,0 | 3,6 | 2,0 | … |
| Probabilidad | 52 % | 35 % | 7 % | … |

## 3. La temperatura: cuánto arriesga el modelo

La temperatura divide los puntajes **antes** del softmax, y con eso cambia qué tan "filosa" o "plana" resulta la distribución de probabilidades:

| Temperatura | Efecto | Se parece a… |
|---|---|---|
| **Baja** (cercana a 0) | Las opciones más probables absorben casi todo | Un empleado cuidadoso que siempre elige la opción segura |
| **1** | Se mantienen las probabilidades originales del modelo | El comportamiento "natural" |
| **Alta** (mayor que 1) | La distribución se aplana y las opciones improbables ganan chances | Alguien que improvisa y se arriesga |

El ejemplo del tema calcula las probabilidades de seis palabras que podrían completar "Mi mascota es un…", con tres temperaturas distintas:

```bash
python3 ejemplos/muestreo.py
```

![Barras agrupadas: con temperatura baja casi todo el porcentaje es de "perro"; con temperatura alta se reparte y hasta "escritorio" tiene chances](diagramas/temperatura.png)

Con temperatura baja, "perro" concentra casi el 80 % y las demás casi desaparecen. Con temperatura alta, el reparto se aplana, y hasta "escritorio", que no tiene sentido después de "Mi mascota es un…", llega a casi el 2 % de probabilidad. En un texto largo, ese tipo de elecciones se acumulan y generan errores.

El caso extremo es la **temperatura 0**, también llamada elección voraz (*greedy*): siempre se elige la opción más probable. Las respuestas son muy repetibles, pero no siempre son las mejores, porque el modelo puede caer en repeticiones y en respuestas sosas.

## 4. Top-k y top-p: recortar la cola

Aun con una temperatura moderada, quedan miles de tokens con una probabilidad diminuta que casi nunca deberían elegirse. Dos filtros recortan esa "cola" antes de elegir:

- **Top-k** se queda solo con los *k* tokens más probables y reparte la probabilidad entre ellos. Con `k = 2`, en el ejemplo, solo quedan "perro" y "gato".
- **Top-p** (o muestreo por núcleo) se queda con los tokens más probables hasta que sus probabilidades sumen *p* (por ejemplo 0,9). La cantidad de candidatos **se adapta**: si el modelo está muy seguro, quedan pocos, y si duda, quedan más.

Top-p suele preferirse porque se ajusta a cada momento del texto. Holtzman et al. mostraron que el muestreo por núcleo evita tanto el texto repetitivo como el incoherente.

## 5. Cómo se combinan en la práctica

Los parámetros de una API suelen incluir la temperatura y top-p, y a veces top-k, y se aplican uno después del otro. Una regla común es **ajustar un solo parámetro por vez**: si movés varios a la vez, es difícil saber cuál produjo el cambio. Los nombres, los rangos y los valores por defecto cambian de un proveedor a otro y entre versiones, así que conviene consultar la documentación del que uses.

## 6. Qué configurar según la tarea

| Tarea | Conviene | Por qué |
|---|---|---|
| Extraer datos, clasificar, generar código | Temperatura baja | Se busca repetibilidad y precisión |
| Responder con base en documentos | Temperatura baja | Hay menos riesgo de invención |
| Redactar, hacer lluvia de ideas, buscar nombres | Temperatura media o alta | Se busca variedad |
| Comparar versiones de un prompt | Temperatura baja y semilla fija, si existe | Así las diferencias vienen del prompt y no del azar |

## 7. Tres ideas equivocadas frecuentes

- **"Con temperatura 0 el resultado es siempre idéntico."** Es mucho más repetible, pero no siempre idéntico. El cálculo en hardware real puede introducir pequeñas diferencias numéricas, y cuando dos tokens están casi empatados, esas diferencias pueden cambiar la elección.
- **"Más temperatura es más creatividad."** Más temperatura da más variedad y también más errores. La creatividad útil suele venir de un buen pedido, no de subir el azar.
- **"Con temperatura alta el modelo alucina más y con temperatura baja no alucina."** La temperatura alta aumenta la chance de elegir tokens improbables, lo que contribuye a los errores, pero el modelo también inventa con temperatura 0. El tema *Alucinaciones y límites* explica por qué.

## Para seguir

Ya sabés cómo se elige cada token. El paso siguiente es cómo escribir el pedido que orienta esas probabilidades, en el tema *Prompting*.

## Ver también
- [LLM](../llm/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Prompting](../prompting/README.md)
