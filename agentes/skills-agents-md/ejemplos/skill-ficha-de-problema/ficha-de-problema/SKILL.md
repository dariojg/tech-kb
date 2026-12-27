---
name: ficha-de-problema
description: Ayuda a redactar una ficha de problema (que duele, a quien, como se resuelve hoy, como sabria que mejoro) y revisa que este completa. Usar cuando alguien quiera definir o acotar un problema propio para resolver con IA.
license: MIT
metadata:
  autor: tech-kb
  version: "1.0"
---

# Ficha de problema

## Cuando usarla
Cuando la persona trae una idea vaga ("quiero automatizar mi trabajo") y hay que convertirla en un problema concreto.

## Pasos
1. Pedi, de a una por vez, las cuatro respuestas: que duele, a quien, como se resuelve hoy y como sabria que mejoro.
2. Redactá la ficha con el formato de `references/formato.md`.
3. Ejecutá `python scripts/revisar.py ficha.md` y corregí lo que marque.
4. Si el problema no es de informacion (por ejemplo, es fisico), decilo y proponé acotarlo.

## Reglas
- No inventes datos: si falta una respuesta, preguntala.
- Una ficha por problema.
