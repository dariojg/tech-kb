# Tool use: conceptos

El uso de herramientas (*tool use*) es lo que permite que un modelo de lenguaje haga cosas además de escribir: consultar datos, calcular, enviar un correo. Este documento explica cómo se logra sin que el modelo ejecute nada por sí mismo, cómo se describe una herramienta, cómo se diseñan buenas herramientas y qué cuidados de seguridad hay que tener. Es la base de lo que después se llama un agente.

## 1. El problema

Un modelo de lenguaje solo **recibe texto y devuelve texto**. No puede consultar una base de datos, enviar un correo, hacer una cuenta exacta ni saber qué hora es. Pero muchísimas tareas útiles necesitan justamente eso.

La solución no consiste en hacer que el modelo "ejecute" cosas, sino en **dejar que *pida* cosas y que otro programa las ejecute**.

## 2. La idea: un pedido estructurado

En lugar de una respuesta, el modelo puede producir **un pedido con formato fijo**, casi siempre JSON, que dice "quiero usar esta herramienta con estos argumentos":

```json
{ "name": "buscar_stock", "input": { "producto": "silla" } }
```

Ese JSON **no hace nada por sí mismo**: es texto. Un programa lo lee, ejecuta la función real y le devuelve el resultado al modelo para que siga.

## 3. El ciclo completo

El recorrido involucra a cuatro participantes: el usuario, tu programa (la aplicación que rodea al modelo), el modelo y la herramienta.

![Diagrama de secuencia: el programa describe las herramientas al modelo, el usuario pregunta, el modelo pide una herramienta, el programa la ejecuta, devuelve el resultado al modelo y el modelo redacta la respuesta](diagramas/ciclo-de-herramientas.png)

En palabras, los pasos son:

1. Tu programa **describe** al modelo las herramientas disponibles.
2. El usuario hace una pregunta.
3. El modelo decide si responde directamente o si necesita una herramienta.
4. Si la necesita, devuelve un **pedido de herramienta** en lugar de una respuesta.
5. **Tu programa ejecuta** la función real. Es el único momento en que ocurre una acción.
6. Tu programa le devuelve el **resultado** al modelo.
7. El modelo usa ese resultado para redactar la respuesta final, o pide otra herramienta, y el ciclo se repite desde el paso 4.

El ejemplo del tema muestra este ciclo funcionando:

```bash
python3 ejemplos/tool_use_simulado.py
```

```text
USUARIO: ¿Cuánto es 17 por 23?
MODELO pide herramienta: {"name": "calcular", "input": {"expresion": "17 * 23"}}
PROGRAMA ejecuta y devuelve: 391
MODELO : El resultado es 391.
```

El "modelo" del ejemplo es falso y sigue reglas fijas, para que se vea el protocolo sin gastar nada.

**La idea más importante de este tema es que el modelo nunca ejecuta nada.** Solo escribe un pedido. Quien decide si se ejecuta, y quien lo ejecuta, es tu programa, y en esa frontera se aplican los permisos, la validación y la seguridad.

## 4. Cómo se describe una herramienta

Cada herramienta se describe con tres cosas: un **nombre**, una **descripción** y un **esquema de sus entradas**. Esta es la forma típica en una API (Anthropic usa esta estructura y las demás son muy parecidas):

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

**La descripción es lo más importante**, porque es lo único que el modelo lee para decidir cuándo y cómo usar la herramienta. Es *prompting* aplicado a una función.

### Lo que el modelo pide y lo que se le devuelve

Cuando el modelo decide usar una herramienta, su respuesta incluye un bloque como este:

```json
{ "type": "tool_use", "id": "toolu_01", "name": "buscar_stock", "input": { "producto": "silla" } }
```

Tu programa contesta en el mensaje siguiente con el resultado, citando el identificador del pedido:

```json
{ "type": "tool_result", "tool_use_id": "toolu_01", "content": "12" }
```

Los nombres exactos de los campos varían según el proveedor, así que conviene consultar su documentación.

## 5. Por qué importa tanto

Las herramientas compensan, una por una, las debilidades del modelo que se vieron en los temas anteriores:

| Debilidad del modelo | Herramienta que la compensa |
|---|---|
| Se equivoca en las cuentas (el tema *Tokens y tokenización* explica por qué) | Una calculadora |
| No sabe lo reciente (el tema *Entrenamiento*) | Una búsqueda en la web |
| Inventa datos (el tema *Alucinaciones y límites*) | La consulta a una base de datos o a documentos |
| No puede actuar | Enviar un correo, crear un evento, editar un archivo |
| No ve tu información | Leer archivos o consultar tus sistemas |

El tema *RAG* es un caso particular: la búsqueda de fragmentos es, en el fondo, una herramienta.

## 6. Razonar y actuar: el patrón ReAct

Combinar razonamiento con acciones funciona mejor que cada cosa por separado. El patrón **ReAct** (Yao et al.) alterna un pensamiento, una acción y una observación:

![Secuencia ReAct: pensamiento sobre qué falta, acción de buscar el stock, observación con el resultado, nuevo pensamiento y respuesta final](diagramas/react.png)

El pensamiento explícito ayuda al modelo a decidir la próxima acción, por la misma razón por la que ayuda pedirle que razone paso a paso (el tema *Prompting* lo explica). Y cada observación entra al contexto para el paso siguiente.

## 7. Varias herramientas, varios pasos

Con más de una herramienta, y un bucle que se repite hasta que el modelo responde sin pedir ninguna, se obtiene un **agente**. Con dos o tres herramientas ya se resuelven tareas de varios pasos. Por ejemplo, para "mandale a Ana el stock de sillas" el modelo encadena tres pedidos: `buscar_stock`, `buscar_contacto` y `enviar_mail`.

## 8. Diseñar buenas herramientas

Las herramientas se diseñan **para un modelo**, que las lee como un texto. Siete criterios ayudan:

1. **Pocas y claras.** Muchas herramientas parecidas confunden la elección.
2. **Nombres y descripciones precisos**, que digan cuándo usarlas y cuándo no.
3. **Entradas simples y bien tipadas**, con una descripción por campo y ejemplos.
4. **Salidas concisas y útiles.** El resultado entra al contexto, y devolver 50.000 líneas lo llena. Conviene filtrar y resumir.
5. **Errores que expliquen.** Un mensaje claro ("el producto 'siya' no existe; productos válidos: silla, mesa") permite que el modelo se corrija solo.
6. **Mínimo privilegio.** La herramienta solo debe poder hacer lo necesario.
7. **Confirmación humana** para las acciones irreversibles.

## 9. Seguridad: el que ejecuta sos vos

Como tu programa ejecuta lo que el modelo pide, hay que **tratar cada pedido como una entrada no confiable**:

- **Validá los argumentos** antes de ejecutar. El ejemplo del tema rechaza las expresiones con caracteres no permitidos.
- **Nunca pases texto del modelo directo a un intérprete** (`eval`, una terminal, SQL) sin controlarlo. Un modelo puede ser manipulado para producir un argumento peligroso, como explica la inyección de instrucciones en el tema *Alucinaciones y límites*.
- **Limitá qué puede hacer cada herramienta** y a qué datos accede.
- **Pedí aprobación** para las acciones sensibles.
- **Registrá** qué se pidió y qué se hizo.

## 10. MCP: un estándar para no reescribirlo todo

Cada aplicación solía inventar su propio formato de herramientas. **MCP** (*Model Context Protocol*) es un estándar para que una herramienta se escriba una sola vez, como *servidor*, y pueda usarla cualquier agente compatible. Es la misma idea, normalizada. Se explica en el tema *MCP*.

## 11. Qué conviene recordar

1. El modelo solo pide; tu programa ejecuta.
2. La descripción de la herramienta es un prompt: de ella depende que se use bien.
3. Las herramientas compensan las debilidades del modelo (cuentas, datos recientes, acciones).
4. Un bucle de pedidos y resultados es la semilla de un agente.
5. Todo pedido del modelo es una entrada no confiable.

## Para seguir

El tema *Multimodal* amplía lo que el modelo puede percibir, y el tema *Agente y harness* junta todo: el bucle, las herramientas, los permisos y el contexto.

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
