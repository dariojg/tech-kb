# Conceptos de n8n

## 1. El escenario que lo justifica
Tenés un negocio chico. Cada vez que alguien completa un pedido por formulario, hacés a mano siempre lo mismo: copiar los datos a una hoja, calcular el total, avisar por mensaje al equipo, y si el monto es alto, pedirle permiso a alguien antes de seguir. Son cuatro tareas repetitivas, siempre en el mismo orden, con las mismas reglas.

Eso es **automatizar un proceso**: describir una sola vez el orden de los pasos y las reglas, y dejar que una máquina lo repita. n8n es la herramienta donde lo describís **dibujando**: un diagrama de cajas conectadas por flechas que además se ejecuta.

Según su documentación, la unidad es el **workflow** (flujo): una colección de nodos que automatiza un proceso. Un flujo empieza cuando ocurre una condición (llegó un formulario, es lunes a las 9, alguien llamó a una URL) y termina cuando el último nodo terminó su trabajo.

### Por qué importa para sistemas con IA
Un modelo de lenguaje, por sí solo, responde cuando le preguntás. No sabe esperar a que llegue un pedido, ni escribir en una hoja, ni pedirte aprobación. n8n es la **estructura alrededor**: decide cuándo se despierta el sistema, qué datos entran, qué pasos se encadenan, cuándo interviene una persona y qué se hace con el resultado. El modelo es una caja más del diagrama.

## 2. Las tres piezas

```text
[Disparador] ──► [Nodo] ──► [Nodo] ──► [Nodo]
 qué lo inicia    hace algo   transforma  actúa
```

- **Disparador (trigger):** el nodo que inicia una ejecución. Un flujo tiene al menos uno. Ejemplos: inicio manual, horario, webhook, formulario, chat.
- **Nodos:** cada uno hace **una** cosa: leer una hoja, enviar un mensaje, transformar un dato, llamar a un modelo.
- **Conexiones:** las flechas. Definen el orden y por dónde viajan los datos de un nodo al siguiente.

Idea de diseño: un nodo que hace una sola cosa se entiende, se prueba y se reemplaza solo. Cuando un flujo crece, la regla es la misma que para cualquier sistema: piezas chicas con una responsabilidad clara.

## 3. Cómo funciona por dentro: una ejecución de punta a punta
Una **ejecución** es una corrida concreta de un flujo. Seguimos una, con el ejemplo `ejemplos/flujo-basico`:

```text
Inicio manual ──► Crear items ──► Calcular largo ──► Ejecutar comando
```

1. **Se dispara.** Apretás "Execute workflow". n8n crea una ejecución nueva.
2. **El disparador emite.** El inicio manual no trae datos propios: pasa un item vacío al nodo siguiente.
3. **Cada nodo recibe, procesa y entrega.** "Crear items" (un nodo Code) devuelve tres objetos con un campo `texto`. n8n los entrega al siguiente nodo.
4. **El nodo siguiente procesa todo lo que recibió.** "Calcular largo" recibe los tres y le agrega un campo `largo` a cada uno.
5. **El último nodo actúa.** "Ejecutar comando" corre un comando de shell por cada item.
6. **Se guarda el resultado.** La ejecución queda registrada con su estado (éxito o error) y los datos que pasaron por cada nodo, que podés inspeccionar después.

Lo que n8n te muestra en el editor es exactamente esto: al hacer clic en un nodo ves **qué entró y qué salió**. Es la herramienta principal para entender un flujo y para encontrar dónde se rompió.

Dos formas de ejecutar que conviene distinguir:
- **Manual / de prueba:** desde el editor, para construir y depurar. Ves los datos en pantalla.
- **De producción:** el flujo está publicado y se dispara solo ante su evento. No hay pantalla mirando: lo que pasó se consulta en la pestaña de ejecuciones.

## 4. Los datos: items
Esta es la idea más importante de n8n y la que más confunde al principio. Todo lo que pasa entre nodos es **una lista de objetos**; cada objeto es un **item**, con sus datos dentro de la clave `json`:

```json
[
  { "json": { "texto": "hola mundo" } },
  { "json": { "texto": "sistemas inteligentes" } },
  { "json": { "texto": "n8n" } }
]
```

### La consecuencia práctica
**Si un nodo recibe N items, aplica su operación N veces, una por item.** No hace falta escribir ningún bucle. En el ejemplo, el nodo "Ejecutar comando" recibe tres items y corre tres comandos; el resultado fue:

```text
hola mundo tiene 10 caracteres
sistemas inteligentes tiene 21 caracteres
n8n tiene 3 caracteres
```

Esto vale para casi todos los nodos: tres filas de una hoja, tres mensajes enviados; veinte correos, veinte items. Es potente y también una trampa: un flujo que de pronto recibe 500 items hace 500 llamadas a una API (con su costo y sus límites de velocidad).

### Un item, muchas ejecuciones del nodo
Cuando lo que querés es hacer algo **una sola vez** aunque lleguen muchos items (por ejemplo, mandar un único resumen), los nodos suelen ofrecer una opción tipo "ejecutar una vez" (en Execute Command se llama *Execute Once*). Si no la activás, el nodo corre por item.

### Archivos
Los archivos (imágenes, PDF, audio) viajan junto al item en una clave aparte, `binary`, con el contenido codificado en base64. Un item puede tener `json` y `binary` a la vez.

### Qué hacen los nodos con los campos
Algunos nodos **reemplazan** el item (devuelven solo lo que ellos producen); otros **agregan** campos al item que recibieron. El nodo Edit Fields tiene la opción "incluir otros campos" para controlar esto: sin ella, el item que sale tiene *solo* los campos nuevos y perdés `texto`. Es la causa de muchos "¿adónde se fue mi dato?".

## 5. Expresiones: leer los datos del item actual
En cualquier parámetro de un nodo podés pasar de valor fijo a **expresión**: JavaScript entre llaves dobles que se evalúa **para cada item**:

```text
{{ $json.texto }}             el campo "texto" del item actual
{{ $json.texto.length }}      cuántos caracteres tiene
{{ $json["Mi campo"] }}       cuando el nombre tiene espacios
```

Con tres items, `{{ $json.texto.length }}` dio 10, 21 y 3: la misma expresión se evaluó una vez con cada item. Arrastrar un campo desde el panel de entrada hacia un parámetro escribe la expresión solo.

Una expresión puede mezclarse con texto fijo: `echo "{{ $json.texto }} tiene {{ $json.largo }} caracteres"` arma una frase distinta para cada item.

## 6. Los nodos que más se usan

| Nodo | Para qué sirve |
|---|---|
| Manual Trigger | Probar el flujo a mano. |
| Schedule Trigger | Disparar por horario (cada lunes, cada hora). |
| Webhook | Que otro programa dispare el flujo con una llamada HTTP. |
| Form Trigger / Chat Trigger | Una persona dispara el flujo con un formulario o un chat (ver *Formularios y chat con n8n*). |
| Edit Fields (Set) | Agregar, renombrar o calcular campos. |
| IF / Switch | Bifurcar según una condición. |
| Code | Un poco de JavaScript cuando los nodos no alcanzan. |
| Execute Command | Correr un comando de shell en la máquina de n8n. |
| HTTP Request | Llamar a cualquier API que no tenga nodo propio. |
| AI Agent | Un agente que decide qué herramientas usar. |
| Wait | Pausar hasta una hora, una llamada o un formulario. |

### Cuándo Edit Fields y cuándo Code
Edit Fields alcanza para calcular un campo, renombrar o armar un texto: se ve en pantalla, no hay código que mantener. Code conviene cuando necesitás lógica que los nodos no expresan bien (reorganizar una lista, un cálculo con varios pasos). Regla: **probá primero con nodos; usá Code cuando el diagrama se vuelve más confuso que el código**.

### Webhook: URL de prueba y de producción
Cada Webhook tiene dos URLs. La de **prueba** solo existe mientras estás escuchando un evento en el editor y muestra los datos ahí mismo. La de **producción** se registra al publicar el flujo, y sus ejecuciones se ven en la pestaña de ejecuciones. Son direcciones distintas: si el sistema externo apunta a la de prueba, el flujo "deja de funcionar" cuando cerrás el editor. Acepta DELETE, GET, HEAD, PATCH, POST y PUT, y puede exigir autenticación (básica, por cabecera, JWT).

### Execute Command
Corre un comando en el shell de la máquina donde está n8n. Solo existe en instalaciones propias, no en la nube. **Desde n8n 2.0 viene desactivado.** Sin habilitarlo, un flujo que lo usa falla con `Unrecognized node type: n8n-nodes-base.executeCommand`; con la variable `NODES_EXCLUDE='[]'` funciona. Detalle en `referencia.md`.

Por qué es el nodo clave de este repositorio: permite que n8n llame a otros programas de tu máquina (por ejemplo `claude -p` o un script propio), que es cómo un flujo delega trabajo complejo a un agente. Y por qué está desactivado por defecto: ejecuta comandos con el poder de tu usuario, así que nunca debe recibir texto armado por un tercero sin cuidado (ver el riesgo de inyección en los conceptos de *Formularios y chat con n8n*).

### AI Agent
Recibe un **modelo de chat** y **al menos una herramienta**. Para cada consigna, el agente decide qué herramienta llamar, observa el resultado y repite hasta terminar, con un máximo de iteraciones (10 por defecto) para que no gire sin fin. La memoria **no persiste entre sesiones** por defecto. La idea general de agente está en *Agente y harness*.

## 7. Persona en el medio
Un flujo automático puede equivocarse. Para las decisiones que no querés delegar, hay dos formas documentadas de incluir a una persona:

- **Wait:** pausa el flujo y lo retoma tras un tiempo, a una hora determinada, cuando alguien llama a una URL propia de esa ejecución, o cuando se envía un formulario. Las esperas largas se guardan en la base de datos: el flujo no queda "ocupando" memoria mientras espera.
- **Revisión humana de herramientas del agente:** antes de que el agente use una herramienta, un revisor aprueba o rechaza por un canal (chat, Slack, Telegram, correo y otros). Si rechaza, la acción se cancela y el agente es informado.

Patrón de diseño: **automatizá lo reversible y poné una persona delante de lo irreversible** (enviar un correo a un cliente, pagar, borrar).

## 8. Credenciales
Son datos de autenticación (claves de API, tokens, acceso OAuth) guardados **aparte** del flujo. Se crean una vez, y cada nodo elige la suya de una lista. Al guardarla, n8n la prueba. La consecuencia importante: **el archivo del flujo no contiene secretos**, así que se puede exportar, versionar en git y compartir. Al importarlo en otra instalación hay que volver a asignar las credenciales (ver los problemas conocidos de *Google Sheets en n8n*).

## 9. n8n y MCP
- **MCP Client Tool:** conecta un agente a un servidor MCP externo. La documentación describe un endpoint SSE; no menciona stdio.
- **MCP Server Trigger:** expone herramientas de n8n a clientes MCP, con SSE y HTTP en streaming. **No soporta stdio.**

Consecuencia de diseño: un servidor MCP propio pensado para usarse desde n8n debe ofrecerse **por HTTP**, no por stdio (ver *MCP (Model Context Protocol)*).

## 10. Cómo se guarda un flujo
Un flujo es un archivo JSON con una lista `nodes` (nombre, tipo, versión, posición, parámetros) y un objeto `connections` indexado por el nombre del nodo de origen:

```json
"connections": {
  "Crear items": { "main": [[ { "node": "Calcular largo", "type": "main", "index": 0 } ]] }
}
```

Eso significa que un flujo **es un documento**: se exporta, se compara, se versiona en git, se importa en otra máquina y, lo que importa para esta materia, **un agente puede escribirlo**. El ejemplo `ejemplos/flujo-basico/workflow.json` es un flujo completo en menos de 70 líneas.

## 11. Dónde se queda corto
- **No es un lenguaje de programación.** Para lógica compleja, el diagrama se vuelve ilegible: delegá esa parte a un nodo Code o a un script.
- **Un flujo con muchos items puede ser lento o caro** si cada item llama a una API de pago.
- **Los errores de un nodo detienen la ejecución** salvo que configures qué hacer ante un fallo (continuar, reintentar, enviar a otra rama).
- **Todo lo que no esté en n8n sigue siendo tuyo:** el servidor tiene que estar prendido para que un disparador por horario funcione.

## 12. Cómo seguir
1. Corré `ejemplos/flujo-basico/` y mirá, nodo por nodo, qué entra y qué sale.
2. Hacé `practica.md`.
3. Seguí con los disparadores que exponen un flujo a otras personas: *Formularios y chat con n8n*.

## Ver también
- [Formularios y chat con n8n](../formularios-chat-n8n/README.md)
- [Los conceptos de Formularios y chat con n8n](../formularios-chat-n8n/conceptos.md)
- [Agente y harness](../../fundamentos/agente-y-harness/README.md)
- [Los problemas conocidos de Google Sheets en n8n](../google-sheets/problemas.md)
- [MCP (Model Context Protocol)](../../protocolos/mcp/README.md)
