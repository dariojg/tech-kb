# Tool use · Práctica

## 1. Seguir el ciclo
```bash
python3 ejemplos/tool_use_simulado.py
```
1. Marcá en la salida: dónde el modelo **pide**, dónde el programa **ejecuta**, dónde el modelo **redacta**.
2. ¿Qué parte del ciclo es código nuestro y cuál es el "modelo"?

## 2. Agregar una herramienta
En el script:
1. Sumá una herramienta `a_mayusculas(texto)` a `HERRAMIENTAS` y a `IMPLEMENTACIONES`.
2. Modificá `modelo_falso` para que, si el usuario menciona "mayúsculas", la pida.
3. Probá `conversar("Pasá 'hola' a mayúsculas")`.

## 3. Intentar romper la validación
Llamá a `calcular` con `__import__('os').system('ls')` o con letras. ¿Qué responde? Después comentá el control de caracteres y pensá qué hubiera pasado.
**Para pensar:** ¿qué principio de la sección 9 aplica?

## 4. Escribir una descripción
Imaginá una herramienta `crear_evento(titulo, fecha, hora)` para un calendario.
1. Escribí su descripción de modo que el modelo sepa **cuándo usarla y cuándo no**.
2. Definí el esquema de entradas con una descripción por campo y el formato de fecha.
3. Escribí un mensaje de error útil para una fecha inválida.

## 5. Con un modelo real (opcional)
Con la documentación de uso de herramientas de un proveedor, definí la herramienta `calcular` y hacele una pregunta con cuentas. Observá el bloque `tool_use` que devuelve y el `tool_result` que tenés que enviar.

## 6. Elegir herramientas
Para un asistente de un estudio de diseño que ayuda con presupuestos, listá 4 herramientas que le darías, 1 que **no** le darías, y cuáles requerirían aprobación humana.

## Autoevaluación
1. ¿Quién ejecuta realmente una herramienta?
2. ¿Qué tres cosas definen una herramienta?
3. ¿Por qué la descripción es tan importante?
4. ¿Qué debilidades del modelo compensan las herramientas?
5. ¿Qué es el patrón ReAct?
6. ¿Por qué la salida de una herramienta no debería ser enorme?
7. Nombrá tres medidas de seguridad al ejecutar lo que pide el modelo.
8. ¿Qué problema resuelve MCP?

<details><summary>Pistas</summary>

1. Tu programa.
2. Nombre, descripción y esquema de entradas.
3. Es lo único que el modelo lee para decidir cuándo usarla.
4. Cuentas, datos recientes, invención de datos, acción en el mundo.
5. Alternar pensamiento, acción y observación.
6. Entra al contexto y lo llena.
7. Validar argumentos, mínimo privilegio, confirmación humana, registro.
8. Un formato común para que una herramienta funcione con cualquier agente.
</details>
