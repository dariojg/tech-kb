# Conceptos del A2A Inspector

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

## 6. Qué se verificó y qué no
Se instaló con `go install`, arrancó, imprimió la URL con token y rechazó con 401 una petición sin token. La interfaz gráfica no se recorrió.
