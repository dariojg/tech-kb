# Conceptos del A2A Inspector

## 0. El escenario
Construiste un agente que resume documentos y lo publicaste para que otros agentes lo usen (ver `../a2a/`). Un compañero lo prueba desde su sistema y no funciona. ¿Falla tu agente? ¿Falla su cliente? ¿Está mal la tarjeta? Sin una herramienta que muestre qué se dijeron realmente, es adivinar.

El A2A Inspector es un **cliente de prueba con ventanas a todo lo que pasa**. Hace de agente cliente, pero en vez de decidir solo, te deja mirar cada paso y escribir a mano lo que envía. Es para A2A lo que el MCP Inspector es para MCP: sacar al modelo de la ecuación y mirar el protocolo desnudo.

## 0.1 Cómo funciona por dentro
```text
Tu navegador ◄──► Inspector (programa local, puerto 8080) ◄──HTTP / gRPC──► Tu agente A2A
                          │
                          └─ guarda cada intercambio para mostrarlo en la pestaña de tráfico
```
1. Arrancás el programa apuntando al agente (`-a localhost:9999`). El Inspector escucha en tu máquina y abre el navegador con un **token de sesión**: es lo que impide que otra página o programa de tu equipo use el Inspector para hablar con tus agentes.
2. Descarga la **tarjeta** del agente y decide qué versión del protocolo habla (1.0 o 0.3) mirando su contenido.
3. Cuando enviás un mensaje desde el chat, el Inspector arma la petición del protocolo, la manda al agente y **registra tanto lo enviado como lo recibido**.
4. La respuesta se interpreta (mensaje, tarea, estado) y se muestra bonita; la versión cruda queda en la pestaña de tráfico.

## 0.2 Un recorrido típico
1. Levantás el agente de ejemplo (`../a2a/ejemplos/agente-resumen/`).
2. Abrís el Inspector hacia él: ves la tarjeta, sus habilidades y si valida.
3. Mandás "resumí esto: ..." desde el chat y ves la respuesta del agente.
4. En la pestaña de tráfico mirás la petición real. Si tu compañero falla, comparás su petición con esta: casi siempre la diferencia está en la versión del protocolo (`message/send` de la 0.3 contra `SendMessage` de la 1.0) o en la autenticación.
5. Editás la petición a mano (la rompés a propósito) y comprobás que tu agente responde con un error claro y no con un fallo opaco.

## 1. Para qué sirve
Tres preguntas que resuelve:
1. ¿La **tarjeta** del agente es válida y dice lo que yo creo?
2. ¿El agente **responde** como espera la especificación?
3. ¿Qué **viaja realmente** por la red?

## 2. Cómo se obtiene y se ejecuta
Está escrito en Go y no necesita Python ni Node:
```bash
go install github.com/a2aproject/a2a-inspector@v1.0.0-alpha.2
a2a-inspector -a localhost:9999
```
También hay binarios en la página de releases y una imagen de Docker. Al ejecutarlo escucha en `127.0.0.1:8080`, imprime una URL con un **token de sesión** y abre el navegador. Sin ese token, la API responde 401; se comprobó.

## 3. Qué hace la interfaz
- **Tarjeta:** la descarga, detecta si es v1.0 o v0.3, lista las interfaces y la valida contra la especificación.
- **Chat:** envía mensajes de texto, archivos o datos, con o sin streaming.
- **Tareas:** consultar, listar, cancelar y suscribirse.
- **Notificaciones push:** recibe en un webhook propio.
- **Pestaña de tráfico:** cada intercambio HTTP o llamada gRPC tal como se envió; podés editar una petición y reenviarla.
- **Autenticación:** presets bearer, basic y clave de API, y cabeceras propias.
- **Editor de tarjetas** y un **agente anfitrión** con Gemini que delega a tus agentes.

## 4. Banderas útiles
```bash
a2a-inspector -a localhost:9999                       # abre con una tarjeta
a2a-inspector -e localhost:50051 --transport grpc     # interfaz sin tarjeta
a2a-inspector -a host --auth "Bearer $TOKEN"          # con credenciales
a2a-inspector --no-open --port 8099                   # sin navegador, otro puerto
```
Todas: `a2a-inspector --help`.

## 5. Cuidados
- El agente anfitrión envía tus mensajes y las respuestas de tus agentes a Gemini; necesita `GOOGLE_API_KEY` o `GEMINI_API_KEY`. Sin esa variable no se activa.
- Las peticiones editadas se envían tal cual: pueden ser inválidas a propósito.
- El modo `--hosted` es para servicios compartidos y exige que le pongas control de acceso.
- Dentro de Docker, `localhost` es el contenedor: usá `host.docker.internal`.
