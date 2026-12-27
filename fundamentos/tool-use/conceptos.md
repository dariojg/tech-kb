# Tool use · Conceptos

## 1. El problema
Un modelo de lenguaje solo **recibe texto y devuelve texto**. No puede consultar una base de datos, enviar un correo, hacer una cuenta exacta ni saber qué hora es. Pero muchísimas tareas útiles necesitan justamente eso.

La solución no es hacer que el modelo "ejecute" cosas: es **dejar que *pida* cosas y que otro programa las ejecute**.

## 2. La idea: un pedido estructurado
El modelo puede producir, en lugar de una respuesta, **un pedido con formato fijo** (casi siempre JSON) del tipo "quiero usar esta herramienta con estos argumentos":

```json
{ "name": "buscar_stock", "input": { "producto": "silla" } }
```
Ese JSON **no hace nada por sí mismo**. Es texto. Un programa lo lee, ejecuta la función real y le devuelve el resultado al modelo para que siga.

## 3. El ciclo completo

```text
 1. Vos (la aplicación) le DESCRIBÍS al modelo las herramientas disponibles
 2. El usuario hace una pregunta
 3. El modelo decide: ¿respondo directo o necesito una herramienta?
 4. Si necesita: devuelve un PEDIDO de herramienta (no una respuesta)
 5. TU PROGRAMA ejecuta la función real          ← acá ocurre la acción
 6. Le devolvés el RESULTADO al modelo
 7. El modelo usa ese resultado para redactar la respuesta final
        (o pide otra herramienta, y se repite desde el paso 4)
```
Mirá cómo corre:
```bash
python3 ejemplos/tool_use_simulado.py
```
```text
USUARIO: ¿Cuánto es 17 por 23?
MODELO pide herramienta: {"name": "calcular", "input": {"expresion": "17 * 23"}}
PROGRAMA ejecuta y devuelve: 391
MODELO : El resultado es 391.
```
(El "modelo" del ejemplo es falso, con reglas fijas, para ver el protocolo sin gastar nada.)

**La idea más importante de este tema:** **el modelo nunca ejecuta nada.** Solo escribe un pedido. Quien decide si se ejecuta, y quien lo ejecuta, es tu programa. En esa frontera se aplican los permisos, la validación y la seguridad.

## 4. Cómo se describe una herramienta
Cada herramienta se describe con tres cosas: **nombre**, **descripción** y **esquema de sus entradas**. Con la forma típica de una API (Anthropic usa esta estructura; otras son muy parecidas):

```json
{
  "name": "buscar_stock",
  "description": "Devuelve las unidades en stock de un producto por su nombre. Usar cuando pregunten si hay disponibilidad.",
  "input_schema": {
    "type": "object",
    "properties": { "producto": { "type": "string", "description": "Nombre del producto" } },
    "required": ["producto"]
  }
}
```
**La descripción es lo más importante:** es lo único que el modelo lee para decidir **cuándo y cómo** usar la herramienta. Es *prompting* aplicado a una función (*Prompting*).

### Lo que ve el modelo y lo que devuelve (forma típica)
Cuando decide usar una herramienta, la respuesta incluye un bloque de este estilo:
```json
{ "type": "tool_use", "id": "toolu_01", "name": "buscar_stock", "input": { "producto": "silla" } }
```
Y vos contestás en el siguiente mensaje con el resultado, referenciando el `id`:
```json
{ "type": "tool_result", "tool_use_id": "toolu_01", "content": "12" }
```
Los nombres exactos de los campos varían según el proveedor: consultá su documentación.

## 5. Por qué importa tanto

Resuelve a la vez las debilidades que vimos antes:

| Debilidad del modelo | Herramienta que la compensa |
|---|---|
| Se equivoca en cuentas (*Tokens y tokenización*) | calculadora |
| No sabe lo reciente (*Entrenamiento*) | búsqueda web |
| Inventa datos (*Alucinaciones y límites*) | consulta a una base de datos o a documentos (RAG) |
| No puede actuar | enviar un correo, crear un evento, editar un archivo |
| No ve tu información | leer archivos, consultar tus sistemas |

**RAG es un caso particular:** la búsqueda de fragmentos es una herramienta (*RAG*).

## 6. Razonar y actuar: el patrón ReAct
Combinar razonamiento con acciones funciona mejor que cada cosa por separado. El patrón **ReAct** (Yao et al.) alterna:

```text
Pensamiento: necesito el stock antes de confirmar la venta.
Acción:      buscar_stock(producto="silla")
Observación: 12
Pensamiento: hay stock suficiente, puedo confirmar.
Respuesta:   Sí, hay 12 sillas disponibles.
```
El pensamiento explícito ayuda al modelo a decidir la próxima acción (por la misma razón que el razonamiento paso a paso, *Prompting*), y cada observación entra al contexto para el paso siguiente.

## 7. Varias herramientas, varios pasos
Con más de una herramienta y un bucle que se repite hasta que el modelo responde sin pedir ninguna, tenés un **agente** (*Agente y harness*). Con dos o tres herramientas ya se resuelven tareas de varios pasos:
```text
"Mandale a Ana el stock de sillas" →  buscar_stock → buscar_contacto → enviar_mail
```

## 8. Diseñar buenas herramientas
Las herramientas se diseñan **para un modelo**, que las lee como un texto. Criterios:

1. **Pocas y claras.** Muchas herramientas parecidas confunden la elección.
2. **Nombres y descripciones precisos,** con cuándo usar y cuándo no.
3. **Entradas simples y bien tipadas,** con descripciones por campo y ejemplos.
4. **Salidas concisas y útiles:** el resultado entra al contexto (*Contexto*); devolver 50 000 líneas lo llena. Filtrar y resumir.
5. **Errores que expliquen:** un mensaje claro ("el producto 'siya' no existe; productos válidos: silla, mesa") permite que el modelo se corrija solo.
6. **Mínimo privilegio:** que la herramienta solo pueda hacer lo necesario.
7. **Acciones irreversibles con confirmación humana.**

## 9. Seguridad: el ejecutor sos vos
Como tu programa ejecuta lo que el modelo pide, **tratá cada pedido como entrada no confiable:**
- **Validá los argumentos** antes de ejecutar (el ejemplo rechaza expresiones con caracteres no permitidos).
- **Nunca pases texto del modelo directo a un intérprete** (`eval`, shell, SQL) sin controlarlo. Un modelo puede ser manipulado para producir un argumento peligroso (inyección de instrucciones, *Alucinaciones y límites*).
- **Limitá qué puede hacer cada herramienta** y a qué datos accede.
- **Pedí aprobación** para acciones sensibles.
- **Registrá** qué se pidió y qué se hizo.

## 10. MCP: un estándar para no reescribirlo todo
Cada aplicación inventaba su propio formato de herramientas. **MCP (Model Context Protocol)** es un **estándar** para que una herramienta se escriba una vez como *servidor* y la pueda usar cualquier agente compatible. Es la misma idea, normalizada. Ver *MCP (Model Context Protocol)*.

## 11. Lo que tenés que recordar
1. **El modelo solo pide; tu programa ejecuta.**
2. **La descripción de la herramienta es un prompt:** de ella depende que se use bien.
3. **Las herramientas compensan las debilidades del modelo** (cuentas, datos recientes, acciones).
4. **Un bucle de pedidos + resultados es la semilla de un agente.**
5. **Todo pedido del modelo es entrada no confiable.**

## Para seguir
*Multimodal* amplía lo que el modelo puede percibir. Y *Agente y harness* junta todo: el bucle, las herramientas, los permisos y el contexto.

## Ver también
- [Prompting](../prompting/README.md)
- [Tokens y tokenización](../tokens/README.md)
- [Entrenamiento](../entrenamiento/README.md)
- [Alucinaciones y límites](../alucinaciones-y-limites/README.md)
- [RAG](../rag/README.md)
- [Agente y harness](../agente-y-harness/README.md)
- [Contexto](../contexto/README.md)
- [MCP (Model Context Protocol)](../../protocolos/mcp/README.md)
- [Multimodal](../multimodal/README.md)
