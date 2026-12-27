# Muestreo · Práctica

## 1. Mirar la distribución
```bash
python3 ejemplos/muestreo.py
```
1. ¿Qué probabilidad tiene "perro" con T=0,3? ¿Y con T=2?
2. En las 1000 elecciones con T=2,0, ¿aparece "escritorio"? ¿Cuántas veces?
3. ¿Qué diferencia hay entre el resultado de top-k = 2 y de top-p = 0,9?

## 2. Modificar los puntajes
Cambiá `LOGITS` para una frase tuya (por ejemplo, el siguiente token de "El mejor color para un logo es…").
1. Inventá 6 candidatos con puntajes.
2. Mirá cómo se reparten con T=0,5 y T=1,5.
3. Poné un candidato absurdo con puntaje muy bajo. ¿Con qué temperatura empieza a aparecer?

## 3. Experimento en un chat real (si tu herramienta deja configurar la temperatura)
1. Pedí diez nombres para un negocio con temperatura baja, tres veces. ¿Cuánto se repite?
2. Repetilo con temperatura alta. ¿Qué cambia en variedad y en calidad?

## 4. Elegí la configuración
Para cada tarea, decidí temperatura baja o alta y justificá:
- Convertir un texto en una tabla con campos fijos.
- Proponer cinco ideas de portada.
- Responder preguntas sobre un contrato que pegaste.
- Escribir el mismo mail con cinco tonos distintos.

<details><summary>Pista</summary>Baja, alta, baja, alta (o media).</details>

## Autoevaluación
1. ¿Qué es un logit y en qué se convierte?
2. ¿Qué efecto tiene bajar la temperatura?
3. ¿Qué diferencia hay entre top-k y top-p?
4. ¿Por qué el muestreo es el único lugar con azar?
5. ¿Por qué temperatura 0 no garantiza respuestas idénticas siempre?

<details><summary>Pistas</summary>

1. Un puntaje por token; se convierte en probabilidad con softmax.
2. La distribución se concentra en las opciones más probables.
3. K fijo de candidatos contra suma de probabilidad adaptable.
4. Lo anterior es cálculo determinista de puntajes; la elección es la que sortea.
5. Pequeñas diferencias numéricas pueden cambiar elecciones muy parejas.
</details>
