# Conceptos de n8n

## 1. El problema que resuelve
Escenario: cada vez que alguien llena un formulario de pedido, tenés que copiar los datos a una hoja, calcular algo y avisar por mensaje. Son tres tareas pequeñas, siempre iguales. Un flujo de n8n hace esa secuencia sin que intervengas.

La unidad es el **workflow**: según la documentación, una colección de nodos que automatiza un proceso. Empieza cuando ocurre una condición de disparo y se ejecuta en secuencia.

## 2. Las tres piezas

```text
[Disparador] ──► [Nodo] ──► [Nodo] ──► [Nodo]
 qué lo inicia    hace algo   transforma  actúa
```

- **Disparador (trigger):** el nodo que inicia la ejecución. Ejemplos: manual, horario, webhook, formulario, chat.
- **Nodos:** cada uno hace una cosa. Reciben datos, los procesan y devuelven datos.
- **Conexiones:** definen el orden y por dónde viajan los datos.

## 3. Cómo viajan los datos: items

Esta es la idea más importante. Según la documentación, todo lo que pasa entre nodos es **una lista de objetos**, y cada objeto (un *item*) guarda sus datos bajo la clave `json`:

```json
[
  { "json": { "texto": "hola mundo" } },
  { "json": { "texto": "n8n" } }
]
```

Consecuencia práctica: **si un nodo recibe N items, hace su operación N veces, una por item**. En el ejemplo `flujo-basico`, el nodo que ejecuta un comando recibe tres items y corre tres comandos.

Los archivos viajan en la clave `binary`, con el contenido en base64.

## 4. Expresiones: leer datos del item actual

En cualquier parámetro podés cambiar a modo **expresión** y escribir JavaScript entre llaves dobles:

```text
{{ $json.texto }}            el campo "texto" del item actual
{{ $json.texto.length }}     cuántos caracteres tiene
{{ $json["Mi campo"] }}      si el nombre tiene espacios
```

Arrastrar un campo desde la vista de entrada hacia un parámetro genera esa expresión sola. Probado en `ejemplos/flujo-basico`: `{{ $json.texto.length }}` dio 10, 21 y 3 para los tres textos.

## 5. Los nodos que más se usan en este repo

| Nodo | Para qué |
|---|---|
| Manual Trigger | Probar un flujo a mano. |
| Webhook | Que otro programa dispare el flujo con una llamada HTTP. |
| Code | Un poco de JavaScript cuando los nodos no alcanzan. |
| Edit Fields (Set) | Agregar o renombrar campos. |
| Execute Command | Correr un comando de shell en la máquina de n8n. |
| AI Agent | Un agente que decide qué herramientas usar. |
| Wait | Pausar hasta una hora, una llamada o un formulario. |

### Webhook: URL de prueba y de producción
El nodo tiene dos URLs. La de **prueba** se registra mientras escuchás un evento en el editor y muestra los datos ahí. La de **producción** se registra al publicar el flujo, y sus ejecuciones se ven en la pestaña de ejecuciones. Acepta DELETE, GET, HEAD, PATCH, POST y PUT, y puede exigir autenticación (básica, por cabecera, JWT).

### Execute Command
Corre comandos en el shell de la máquina donde está n8n. Solo existe en instalaciones propias, no en la nube. **Desde n8n 2.0 viene desactivado.** En la prueba hecha para esta ficha, sin habilitarlo el flujo falla con `Unrecognized node type: n8n-nodes-base.executeCommand`; habilitado, funciona. Detalle en `referencia.md`.

Dos modos: ejecutar una vez, o una vez por item recibido.

### AI Agent
Recibe un modelo de chat y **al menos una herramienta**. El agente decide qué herramienta llamar y repite hasta terminar. Tiene un máximo de iteraciones (10 por defecto). La memoria no persiste entre sesiones.

## 6. Persona en el medio

Dos formas documentadas:
- **Wait:** pausa el flujo y lo retoma tras un tiempo, a una hora, cuando se llama a una URL propia de esa ejecución, o cuando se envía un formulario. Las esperas largas se guardan en la base de datos.
- **Revisión humana de herramientas del agente:** antes de que el agente use una herramienta, un revisor aprueba o rechaza por un canal (chat, Slack, Telegram, correo y otros). Si rechaza, la acción se cancela y el agente es informado.

## 7. Credenciales

Son datos de autenticación guardados aparte del flujo (claves de API, tokens). Se crean una vez y los nodos las eligen de una lista. Al guardarlas, n8n las prueba. Así el archivo del flujo se puede compartir sin exponer claves.

## 8. n8n con MCP
- **MCP Client Tool:** conecta un agente a un servidor MCP externo. La documentación describe un endpoint SSE; no menciona stdio.
- **MCP Server Trigger:** expone herramientas de n8n a clientes MCP, con SSE y HTTP en streaming. **No soporta stdio.**

Consecuencia: un MCP propio pensado para n8n debe ofrecerse por HTTP.

## 9. Estructura de un flujo guardado

Un flujo es un JSON con una lista `nodes` (nombre, tipo, versión, posición, parámetros) y un objeto `connections` indexado por el nombre del nodo de origen:

```json
"connections": {
  "Crear items": { "main": [[ { "node": "Calcular largo", "type": "main", "index": 0 } ]] }
}
```

Ese JSON se exporta, se versiona en git y se importa en otra instalación. Ver `ejemplos/flujo-basico/workflow.json`.

## 10. Siguiente paso
Ejecutá `ejemplos/flujo-basico/` y después hacé `practica.md`.
