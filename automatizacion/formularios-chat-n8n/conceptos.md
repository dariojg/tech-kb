# Conceptos de formularios y chat en n8n

## 1. El problema que resuelve
Hiciste un flujo que calcula un pedido y lo registra. Pero lo único que lo activa es que vos aprietes un botón. Para que sea útil, **otra persona** tiene que poder usarlo: un cliente completa un pedido, una compañera le habla al asistente. Podrías construir una página web y una ventana de chat; en cambio, n8n las genera por vos con dos nodos disparadores que traen la interfaz incluida.

## 2. Cómo funciona por dentro
```text
persona ─► página que n8n sirve (/form/pedido  ó  /webhook/<id>/chat)
              │  la persona envía los datos
              ▼
        n8n arranca una ejecución con esos datos como primer item
              │  nodos...
              ▼
        respuesta: "gracias" al enviar (formulario)  ó  el campo "output" del último nodo (chat)
```
Por dentro, ambos son **webhooks**: direcciones HTTP que esperan una llamada (ver los conceptos de *n8n*). La diferencia es que n8n les agrega una página web (el formulario) o un protocolo de conversación (el chat), de modo que no tengas que escribir ninguno de los dos. Por eso heredan lo mismo que el Webhook: URL de prueba y de producción, y la necesidad de publicar el flujo.

## 3. Un recorrido típico
1. Importás y publicás `formulario-pedido.json`.
2. Abrís `http://localhost:5688/form/pedido` en el navegador y completás nombre y cantidad.
3. n8n arranca una ejecución: un nodo calcula el total y otro registra `Ana;3;4500`.
4. Lo mismo desde la terminal con `curl`, para ver qué viaja realmente.
5. Importás y publicás el chat de eco y le hablás: la respuesta es el campo `output` del último nodo.

## 4. Un disparador que además tiene cara
Un Webhook espera que un programa lo llame. Estos dos nodos son webhooks con una **interfaz incluida**:
- **Form Trigger:** genera una página con los campos que definas; al enviarla, arranca el flujo con los datos.
- **Chat Trigger:** genera una ventana de chat; cada mensaje arranca una ejecución.

## 5. Form Trigger
### Campos
Cada campo tiene una **etiqueta** (lo que ve la persona), un **nombre de campo** (la clave que verás en `$json`), un **tipo** y si es obligatorio. Tipos: texto, área de texto, número, correo, fecha, desplegable, casillas, botones de opción, archivo, campo oculto, contraseña y HTML propio.

### Dirección
La ruta se fija en las opciones del nodo (`path`). En la prueba, con `path: "pedido"`, el formulario quedó en:
```text
http://localhost:5688/form/pedido
```
Probado: un GET devolvió la página con los campos `nombre` y `cantidad` marcados como obligatorios.

### Probar y publicar
Igual que el Webhook, hay una URL de **prueba** (se registra mientras escuchás en el editor y muestra los datos ahí) y una de **producción** (se registra al publicar; los datos se ven en la pestaña de ejecuciones).

### Qué hace el envío
Se envía por POST con los campos como `field-0`, `field-1`... en el orden definido. Probado: `field-0=Ana`, `field-1=3` arrancó el flujo y el último nodo registró `Ana;3;4500`, donde el total lo calculó un nodo con `{{ $json.cantidad * 1500 }}`. Los nombres que llegan al flujo son los del campo (`nombre`, `cantidad`), no `field-0`.

### Cuándo responde
- **Al enviar:** la persona ve "gracias" de inmediato (lo usado en el ejemplo).
- **Al terminar el flujo:** la persona espera el resultado; si el flujo falla, ve un mensaje de problema.

### Autenticación
Ninguna, **Basic Auth** (usuario y contraseña de una credencial) o **n8n User Auth** (solo usuarios de tu n8n). La documentación no incluye una contraseña propia del formulario; las alternativas que menciona son un campo de código de un solo uso o delegar a un proveedor externo.

### Datos precargados
Una consulta como `?nombre=Ana` precarga campos; solo en la URL de producción.

## 6. Chat Trigger
### Dos modos
- **Chat alojado:** n8n sirve la interfaz.
- **Chat incrustado:** vos ponés el widget `@n8n/chat` o tu propia interfaz en otra página, apuntando a la URL del chat.

### Público o no
"Make Chat Publicly Available" decide si cualquiera con el enlace puede usarlo. **Mantenelo apagado mientras construís.** Con la opción activa, hay que pensar en autenticación y en el costo: cada mensaje es una ejecución (y, si hay un modelo de pago detrás, una llamada que cuesta).

### El mensaje que llega
El protocolo del chat es un POST con el mensaje y un identificador de sesión. Probado, con el chat público:
```bash
curl -X POST http://localhost:5688/webhook/chat-eco-0001/chat \
  -H 'Content-Type: application/json' \
  -d '{"action":"sendMessage","sessionId":"sesion-1","chatInput":"hola equipo"}'
```
Dentro del flujo, el texto está en `$json.chatInput` y la sesión en `$json.sessionId`. La respuesta fue `{"output":"Recibi: hola equipo (sesion sesion-1)"}`.

### Qué se responde
El nodo devuelve al chat el campo llamado **`output`** (o `text`) del último nodo. Si usás otro nombre, se envía el objeto entero. En el ejemplo, un nodo "Armar respuesta" crea el campo `output`.

### Sesiones y memoria
`sessionId` identifica la conversación. "Cargar sesión previa" requiere un nodo de memoria; sin memoria, cada mensaje se procesa sin el historial. El nodo de memoria y el agente deben compartir configuración de sesión.

### Chat + agente
Normalmente el Chat Trigger va conectado a un **AI Agent** (ver los conceptos de *n8n*, sección 6). En el ejemplo se reemplazó el agente por un nodo simple para no depender de un modelo: lo que importa acá es el circuito de entrada y salida.

## 7. Seguridad: lo que cambia al exponer
Un flujo disparado por una persona **ya no es tuyo solamente**. Pensá:
- ¿Quién puede enviar? Autenticación o enlace secreto.
- ¿Qué puede provocar? Un formulario que termina en un nodo que ejecuta comandos con datos de la persona es una **inyección** en potencia. En el ejemplo, el nombre se pasa a un comando de shell: es aceptable en una prueba local y peligroso con el público.
- ¿Cuánto cuesta? Un agente con un modelo de pago detrás de un chat público es un riesgo de gasto.
- Si lo exponés fuera de tu red, ver el tema *Cloudflare Tunnel*.

## Decisiones y trampas de diseño
- **Cuándo responder.** Un formulario que responde "gracias" al enviar es simple y robusto. Si hacés que espere el resultado del flujo, la persona queda mirando una pantalla: sirve solo si el flujo es rápido y no falla seguido.
- **Probar con la URL de producción.** La URL de prueba solo existe mientras escuchás en el editor. Si compartís esa dirección, "se rompe" al cerrar el editor.
- **Qué llega al flujo es dato de un tercero.** Lo que una persona escribe en un campo es **entrada no confiable**: nunca lo pases a un comando de shell sin pensar. El ejemplo lo hace para mostrar el mecanismo; con público real, se guarda en una hoja o un archivo con un nodo que no interprete texto.
- **Chat público y costo.** Cada mensaje es una ejecución y, con un modelo de pago detrás, una llamada que cuesta. Mantené el chat privado mientras construís y pensá límites antes de publicarlo.
- **Memoria de la conversación.** `sessionId` identifica la charla, pero sin un nodo de memoria cada mensaje se procesa sin historial. Un asistente que "no se acuerda" casi siempre no tiene memoria conectada.
- **Autenticación.** Un formulario sin autenticación es público. Agregá Basic o limitá por otra vía si lo que dispara importa.

## Siguiente paso
`ejemplos/pedido-y-chat/`.

## Ver también
- [Los conceptos de n8n](../n8n/conceptos.md)
- [Cloudflare Tunnel](../../interfaces/cloudflare-tunnel/README.md)
