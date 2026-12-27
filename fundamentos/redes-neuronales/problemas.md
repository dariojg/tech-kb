# Redes neuronales · Trampas y conceptos que se confunden

| Idea o problema | Qué pasa | Cómo pensarlo |
|---|---|---|
| **Sobreajuste (overfitting)** | la red memoriza los ejemplos de entrenamiento y falla con datos nuevos | evaluar siempre con datos que **no** usó para aprender |
| **Caja negra** | hay millones de pesos y ninguno "dice" qué significa | se evalúa por su comportamiento, no leyendo los pesos |
| **"Funciona como el cerebro"** | la inspiración existió, pero una neurona artificial es una suma ponderada; el cerebro es muchísimo más complejo | es una analogía histórica, no una descripción |
| **Aprender una regla vs memorizarla** | con pocos datos o demasiada capacidad, memoriza | más datos, menos capacidad o regularización |
| **Punto de partida aleatorio** | dos entrenamientos del mismo modelo dan resultados algo distintos | por eso se fijan semillas al comparar |
| **El error baja pero el resultado es malo** | se optimizó una medida que no refleja lo que importa | elegir bien qué se mide |
| **Más grande no siempre es mejor** | necesita más datos y cómputo; puede sobreajustar | adecuar el tamaño al problema |
