# Muestreo · Conceptos

## 1. Qué entrega el modelo y qué falta decidir
Como vimos en el tema *LLM*, en cada paso el modelo entrega **un puntaje por cada token posible** del vocabulario. Esos puntajes se llaman **logits**. Todavía no hay una elección: hay que **convertirlos en probabilidades y elegir uno**. Ese último tramo es el **muestreo** (*sampling*), y es el único lugar donde entra el azar.

```text
logits  →  softmax (con temperatura)  →  probabilidades  →  filtros (top-k, top-p)  →  elegir
```

## 2. Softmax: de puntajes a porcentajes
`softmax` transforma puntajes cualquiera en porcentajes positivos que suman 100 %. Los puntajes más altos reciben mucho más porcentaje que los bajos.

```text
puntajes:        perro 4.0    gato 3.6    loro 2.0   …
probabilidades:  perro 52 %   gato 35 %   loro 7 %   …
```

## 3. Temperatura: cuánto arriesga
La temperatura divide los puntajes **antes** del softmax y cambia lo "filosa" que es la distribución:

| Temperatura | Efecto | Se parece a… |
|---|---|---|
| **baja (cercana a 0)** | las más probables absorben casi todo | un empleado cuidadoso que elige siempre la opción segura |
| **1** | las probabilidades originales del modelo | el comportamiento "natural" |
| **alta (>1)** | se aplana: las improbables ganan chances | alguien que improvisa y se arriesga |

Con el ejemplo ejecutable:
```bash
python3 ejemplos/muestreo.py
```
```text
Probabilidades con temperatura 1.0     perro 52.3 %   gato 35.0 %  …  escritorio 0.1 %
Temperatura 0.3 (más decidido)         perro 79.0 %   gato 20.8 %  …
Temperatura 2.0 (más parejo)           perro 37.4 %   gato 30.6 %  …  escritorio 1.9 %
```
Con temperatura alta, hasta "escritorio" (que no tiene sentido después de "Mi mascota es un…") tiene casi 2 % de chances. En un texto largo, ese tipo de elección acumula errores.

**Temperatura 0 (o "voraz"):** siempre se elige la más probable. Da respuestas muy repetibles. No siempre es lo mejor: puede caer en repeticiones y en respuestas sosas.

## 4. Top-k y top-p: recortar la cola
Aun con temperatura moderada, quedan miles de tokens con probabilidad diminuta que **casi nunca** deberían elegirse. Dos filtros recortan esa "cola" antes de elegir:

- **Top-k:** quedarse **solo con los k más probables** y repartir entre ellos. `k = 2` → solo perro y gato.
- **Top-p (núcleo):** quedarse con **los más probables hasta sumar p** (por ejemplo 0,9). La cantidad de candidatos **se adapta**: si el modelo está muy seguro, quedan pocos; si duda, quedan más.

Top-p suele preferirse porque se ajusta al momento: Holtzman et al. mostraron que el muestreo por núcleo evita tanto el texto repetitivo como el texto incoherente.

## 5. Cómo se combinan en la práctica
Los parámetros de una API suelen incluir temperatura y top-p (y a veces top-k). Se aplican en cadena. Una regla común: **ajustá uno por vez**; mover varios a la vez dificulta saber qué cambió. Los nombres, rangos y valores por defecto cambian de un proveedor a otro y entre versiones: consultá la documentación del que uses.

## 6. Qué configurar según la tarea

| Tarea | Conviene | Por qué |
|---|---|---|
| Extraer datos, clasificar, generar código | temperatura baja | querés repetibilidad y precisión |
| Responder con base en documentos | baja | menos invento |
| Redactar, lluvia de ideas, nombres | media a alta | querés variedad |
| Comparar versiones de un prompt | baja y semilla fija si la hay | para que las diferencias vengan del prompt y no del azar |

## 7. Mitos
- **"Temperatura 0 = determinista"**: es mucho más repetible, pero no siempre idéntico: el cálculo en hardware real puede introducir pequeñas diferencias numéricas que, con empates o casi-empates entre tokens, cambian la elección.
- **"Más temperatura = más creatividad"**: más temperatura da **más variedad y más errores**. La creatividad útil suele venir de un buen pedido, no de subir el azar.
- **"Temperatura alta hace que alucine más"**: aumenta la chance de elegir tokens improbables, lo que contribuye a errores, pero el modelo también inventa con temperatura 0 (ver el tema *Alucinaciones y límites*).

## Para seguir
Ya sabés cómo se elige cada token. Ahora, cómo escribir el pedido que orienta esas probabilidades: *Prompting*.

## Ver también
- [LLM](../llm/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [Prompting](../prompting/README.md)
