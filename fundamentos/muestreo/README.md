# Muestreo: cómo se elige el siguiente token

El paso final de cada vuelta del modelo: de una lista de probabilidades a **una** elección. Explica por qué la misma pregunta da respuestas distintas y qué hacen temperatura, top-k y top-p.

- **Categoría:** Fundamentos
- **Requisitos previos:** *LLM*

## Fuentes
- Holtzman et al., *The Curious Case of Neural Text Degeneration* (top-p / nucleus sampling): https://arxiv.org/abs/1904.09751
- Documentación de la API de cada proveedor sobre los parámetros de generación (nombres y rangos varían).

## Cómo estudiar este tema
1. `conceptos.md`.
2. `ejemplos/muestreo.py` (`python3 ejemplos/muestreo.py`).

## Ver también
- [LLM](../llm/README.md)
