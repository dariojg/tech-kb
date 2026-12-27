# Redes neuronales · Práctica

## 1. Calcular una neurona a mano
Una neurona con pesos `[2, -1]`, sesgo `1` y activación ReLU recibe la entrada `[3, 4]`.
1. Calculá `z = 2·3 + (-1)·4 + 1`.
2. Aplicá ReLU. ¿Qué sale?
3. Repetí con la entrada `[1, 5]`.

<details><summary>Respuesta</summary>1) z = 6 − 4 + 1 = 3 → salida 3. 3) z = 2 − 5 + 1 = −2 → ReLU da 0.</details>

## 2. Ver aprender a la red
```bash
python3 ejemplos/red_xor.py
```
1. ¿Cómo evoluciona el error? ¿Cuándo baja más rápido?
2. Cambiá `OCULTAS = 4` por `1`. ¿Aprende XOR? ¿Por qué?
3. Cambiá `TASA` a `5.0`. ¿Qué pasa con el error?
4. Cambiá `TASA` a `0.001`. ¿Qué observás tras 4000 épocas?

## 3. Otra función
Cambiá `DATOS` para aprender AND (`[1,1] → 1`, el resto 0) y luego OR.
1. ¿Cuánto tarda cada uno comparado con XOR?
2. **Para pensar:** AND y OR son separables con una línea; XOR no. ¿Cómo se refleja en el tiempo de entrenamiento y en la capa oculta necesaria?

## 4. Contar parámetros
Una red tiene 10 entradas, una capa oculta de 20 neuronas y 3 salidas. Contá los parámetros (pesos más sesgos).

<details><summary>Respuesta</summary>(10×20 + 20) + (20×3 + 3) = 220 + 63 = 283.</details>

## 5. La analogía de la montaña
Explicá con tus palabras el descenso del gradiente usando una analogía que **no** sea la de la montaña. Verificá que tu analogía incluya: (a) el error como algo que se quiere bajar, (b) la dirección, (c) el tamaño del paso.

## Autoevaluación
1. ¿Qué tres operaciones hace una neurona?
2. ¿Por qué una red sin activación no lineal no sirve de más que una sola capa?
3. ¿Por qué XOR requiere una capa oculta?
4. ¿Qué calcula la retropropagación?
5. ¿Qué pasa si la tasa de aprendizaje es muy grande? ¿Y muy chica?
6. ¿Por qué las GPU son tan importantes para las redes neuronales?
7. ¿Qué tienen en común la red XOR y un LLM?

<details><summary>Pistas</summary>

1. Multiplicar por pesos, sumar con sesgo, aplicar activación.
2. Las capas lineales encadenadas equivalen a una sola.
3. Los casos no se separan con una línea recta.
4. Cuánto contribuyó cada peso al error, de la salida hacia atrás.
5. Se pasa de largo y el error explota; avanza muy lento.
6. Cada capa es una multiplicación de matrices que se paraleliza.
7. El mecanismo: capas, pesos y entrenamiento por descenso del gradiente.
</details>
