# Conceptos del A2A Inspector

## 1. El problema que resuelve
Construiste un agente que resume documentos y lo publicaste para que otros agentes lo usen (ver *A2A (Agent2Agent)*). Un compañero lo prueba desde su sistema y no funciona. ¿Falla tu agente? ¿Falla el cliente de tu compañero? ¿Está mal la tarjeta? ¿Hablan versiones distintas del protocolo? Sin una herramienta que muestre **qué se dijeron realmente**, es adivinar.

El A2A Inspector es un **cliente de prueba con ventanas a todo lo que pasa**. Hace de agente cliente, pero en lugar de decidir solo, te deja mirar cada paso y escribir a mano lo que envía. Es para A2A lo que el MCP Inspector es para MCP: sacar al modelo de la ecuación y mirar el protocolo desnudo. Responde tres preguntas:
1. ¿La **tarjeta** del agente es válida y dice lo que yo creo?
2. ¿El agente **responde** como espera la especificación?
3. ¿Qué **viaja realmente** por la red?

## 2. Cómo funciona por dentro
```text
Tu navegador ◄──► Inspector (programa local, 127.0.0.1:8080) ◄──HTTP / gRPC──► Tu agente A2A
                          │
                          └─ registra cada intercambio para mostrarlo en la pestaña de tráfico
```
1. Arrancás el programa apuntando al agente (`-a localhost:9999`). El Inspector escucha **solo en tu máquina** y abre el navegador con una URL que incluye un **token de sesión**. Ese token es una protección: sin él la API del Inspector responde 401 (se comprobó). Impide que otra página web o programa de tu equipo use el Inspector para hablarle a tus agentes.
2. Descarga la **tarjeta** del agente y decide qué versión del protocolo habla (1.0 o 0.3), mirando su contenido. Esto es lo que ahorra el misterio de "no se entienden": se ve enseguida si cliente y servidor hablan versiones distintas.
3. Cuando enviás un mensaje desde el chat, el Inspector arma la petición del protocolo, la manda al agente y **registra tanto lo enviado como lo recibido**.
4. La respuesta se interpreta (mensaje, tarea, estado) y se muestra de forma legible; la versión cruda queda en la pestaña de tráfico.

Está escrito en Go, así que no necesita Python ni Node:
```bash
go install github.com/a2aproject/a2a-inspector@v1.0.0-alpha.2
a2a-inspector -a localhost:9999
```
También hay binarios en la página de releases y una imagen de Docker.

## 3. Un recorrido típico
1. Levantás el agente de ejemplo (el ejemplo «agente-resumen» de *A2A (Agent2Agent)*).
2. Abrís el Inspector hacia él. Ves la **tarjeta** y si valida contra la especificación: nombre, interfaces, capacidades y skills.
3. Mandás "resumí esto: ..." desde el chat y ves la respuesta del agente, con los estados por los que pasó la tarea.
4. En la **pestaña de tráfico** mirás la petición real. Si tu compañero falla, comparás su petición con esta. Casi siempre la diferencia está en la **versión del protocolo** (`message/send` de la 0.3 contra `SendMessage` de la 1.0) o en la **autenticación**.
5. **Editás la petición a mano** (la rompés a propósito) y comprobás que tu agente responde con un error claro y no con un fallo opaco.

## 4. Qué hace la interfaz
- **Tarjeta:** la descarga, detecta si es v1.0 o v0.3, lista las interfaces y la valida contra la especificación.
- **Chat:** envía mensajes de texto, archivos o datos, con o sin streaming.
- **Tareas:** consultar, listar, cancelar y suscribirse. Sirve para ver el ciclo de vida (`WORKING`, `COMPLETED`, `INPUT_REQUIRED`) en vivo.
- **Notificaciones push:** recibe en un webhook propio, para probar agentes que avisan al terminar.
- **Pestaña de tráfico:** cada intercambio HTTP o llamada gRPC tal como se envió; podés editar una petición y reenviarla.
- **Autenticación:** presets bearer, basic y clave de API, y cabeceras propias.
- **Editor de tarjetas** y un **agente anfitrión** que usa Gemini para delegar a tus agentes.

## 5. Banderas útiles
```bash
a2a-inspector -a localhost:9999                       # abre con una tarjeta
a2a-inspector -e localhost:50051 --transport grpc     # interfaz sin tarjeta
a2a-inspector -a host --auth "Bearer $TOKEN"          # con credenciales
a2a-inspector --no-open --port 8099                   # sin navegador, otro puerto
```
Todas: `a2a-inspector --help`.

## 6. Cuidados
- El **agente anfitrión** envía tus mensajes y las respuestas de tus agentes a Gemini; necesita `GOOGLE_API_KEY` o `GEMINI_API_KEY`. Sin esa variable no se activa. Si probás con datos confidenciales, no lo uses.
- Las peticiones editadas se envían **tal cual**: pueden ser inválidas a propósito. Es una función, pero no la apuntes a un agente ajeno sin permiso.
- El modo `--hosted` es para servicios compartidos y exige que le pongas control de acceso.
- Dentro de Docker, `localhost` es el contenedor: usá `host.docker.internal` para alcanzar un agente de tu máquina.

## 7. Cuándo usarlo
Cada vez que construís o conectás un agente A2A: **antes** de que otro agente lo use, para verificar tarjeta y respuestas; **cuando algo falla**, para ver el tráfico real. Es la misma disciplina que con MCP: probar la pieza sola antes de culpar al sistema.

## Siguiente paso
`ejemplos/` y `practica.md`; el agente a inspeccionar está en el ejemplo «agente-resumen» de *A2A (Agent2Agent)*.

## Ver también
- [A2A (Agent2Agent)](../a2a/README.md)
- [El ejemplo «agente-resumen» de A2A (Agent2Agent)](../a2a/ejemplos/agente-resumen/README.md)
