# Conceptos de apps de Slack

## 1. El problema que resuelve
Tu equipo vive en Slack. Querés que alguien escriba "@asistente armá el resumen del cliente X" en un canal y que el sistema conteste ahí, a la vista de todos, o que publique el resultado de un flujo en un canal. Una **app de Slack** es un programa con identidad propia en el espacio de trabajo, con los permisos que le dieron.

Comparado con Telegram, Slack está pensado para organizaciones: más configuración (alcances, instalación en el espacio de trabajo), pero también más control sobre qué puede hacer cada app.

## 2. Cómo funciona por dentro
```text
alguien menciona a la app ─► Slack ─► POST a tu URL (Events API)  ó  conexión saliente (Socket Mode)
                                          │  ① verificás la firma
                                          │  ② respondés 200 en menos de 3 segundos
                                          ▼  ③ recién entonces trabajás
                                    chat.postMessage ─► Slack ─► el canal
```
Dos mitades independientes: **recibir** (eventos que Slack te envía, con reglas estrictas de firma y de tiempo) y **publicar** (tu app llama a la API de Slack con su token). La parte delicada es la regla de los tres segundos: un agente que tarda en pensar no puede hacerlo *antes* de contestar el 200; tiene que confirmar la recepción y publicar la respuesta después.

## 3. Un recorrido típico
1. Creás la app con los alcances mínimos y la instalás en el espacio de trabajo.
2. Configurás cómo recibir eventos (URL pública o Socket Mode).
3. Slack manda un desafío `url_verification`; tu receptor lo devuelve.
4. Alguien te menciona: llega un evento firmado; verificás la firma, respondés 200.
5. Tu sistema trabaja y publica con `chat.postMessage` en un hilo.

## 4. Una app, permisos y un token
Se crea una **app** en https://api.slack.com/apps, se le dan **alcances** (permisos) y se **instala** en un espacio de trabajo. Eso genera un **token de bot** (empieza con `xoxb-`) en "OAuth & Permissions". Alcances habituales:
- `chat:write`: publicar mensajes.
- `app_mentions:read`: recibir las menciones al bot.
- `chat:write.public`: publicar en canales públicos donde el bot no es miembro. Sin él, el bot debe estar en el canal.

**Pedí solo lo que usás.** Cada alcance es una autorización.

## 5. Publicar: `chat.postMessage`
```bash
curl -X POST https://slack.com/api/chat.postMessage \
  -H "Authorization: Bearer $SLACK_BOT_TOKEN" \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{"channel": "C123ABC456", "text": "Hola"}'
```
`channel` es el identificador del canal. La respuesta trae `ok`: `{"ok": true, "channel": "...", "ts": "..."}`; si falla, `{"ok": false, "error": "not_in_channel"}` (otros: `missing_scope`, `channel_not_found`). **Slack responde 200 aun cuando falla**: mirá siempre `ok`. El texto debería limitarse a unos 4000 caracteres, y la frecuencia razonable es de más o menos un mensaje por segundo por canal.

## 6. Recibir eventos: dos caminos
La documentación ofrece "dos opciones de entrega de eventos":
- **Una URL HTTP pública** (Events API): Slack hace un POST a tu URL con cada evento. Necesita endpoint público (ver el tema *Cloudflare Tunnel*).
- **Socket Mode:** tu app abre una conexión saliente usando un token de aplicación (`xapp-`, con el alcance `connections:write`). **No necesita URL pública**: es lo que conviene para una notebook sin túnel.

## 7. El desafío de verificación
Al configurar la URL, Slack envía una primera petición de tipo `url_verification` con un `challenge`; tu receptor debe **devolver ese valor**. El ejemplo lo hace, y se probó: `{"type":"url_verification","challenge":"abc123"}` → respuesta `abc123`.

## 8. Verificar que la petición viene de Slack
Cualquiera puede mandar un POST a tu URL pública. Slack firma cada petición:
1. Cabeceras: `X-Slack-Request-Timestamp` y `X-Slack-Signature`.
2. Se arma la cadena `v0:<timestamp>:<cuerpo crudo>`.
3. Se calcula `HMAC-SHA256` con el **Signing Secret** (en "Basic Information") y se le antepone `v0=`.
4. Se compara con la cabecera **en tiempo constante**.
5. Se rechaza si el `timestamp` difiere más de cinco minutos del reloj local (evita repeticiones).

Se usa el cuerpo **crudo**, antes de decodificar el JSON: reserializarlo cambia los bytes y la firma deja de coincidir. Probado con el ejemplo de la documentación de Slack: la implementación da `True` con el vector oficial, `False` si se altera un byte del cuerpo y `False` pasados 6 minutos.

## 9. La regla de los tres segundos
Tu receptor debe responder **HTTP 2xx en menos de tres segundos**. Si no, Slack lo considera fallido y reintenta hasta tres veces (casi inmediato, al minuto y a los cinco), con las cabeceras `x-slack-retry-num` y `x-slack-retry-reason`. Si más del 95 % de los intentos fallan durante 60 minutos, **Slack desactiva tus suscripciones**.

Consecuencia de diseño: **responder primero, trabajar después**. Un agente que tarda diez segundos en razonar no puede hacerlo antes de contestar el 200; tiene que confirmar la recepción y luego publicar la respuesta con `chat.postMessage`. En el ejemplo, el receptor responde 200 y recién entonces entrega el evento al callback.

## 10. Con n8n
El nodo **Slack Trigger** admite eventos como mención al bot, mensaje nuevo en un canal, reacción agregada, archivo compartido. Advertencias de la documentación:
- Slack permite **un solo webhook** por app: para alternar entre URL de prueba y de producción hay que editar la URL en Slack.
- **Desactivá la rotación de tokens**: caducan a las 12 horas y rompen la credencial. Una vez activada no se puede revertir (hay que crear otra app).
- La verificación con Signing Secret está disponible desde n8n 1.106.0.

## 11. Seguridad
- Verificá la firma siempre.
- Token y Signing Secret en variables de entorno.
- Un bot en un canal ve lo que se publica ahí: cuidá a qué canales lo agregás.

## Decisiones y trampas de diseño
- **Responder primero, trabajar después.** Es la regla que más rompe bots nuevos: si pensás antes de contestar el 200, Slack reintenta y tu agente responde dos o tres veces. Confirmá recepción en milisegundos y publicá el resultado con `chat.postMessage`.
- **Deduplicar.** Aun respondiendo rápido, un reintento puede llegar. Guardá el identificador del evento y descartá los repetidos.
- **Alcances mínimos.** Cada permiso que le das a la app es acceso a algo: pedí solo `chat:write` y `app_mentions:read` si eso es lo que usás.
- **Qué ve el bot.** Un bot en un canal ve lo que se publica ahí. Pensá en qué canales lo agregás, sobre todo si manda lo que lee a un modelo en la nube.
- **Socket Mode o URL pública.** En una notebook sin túnel, Socket Mode evita exponer nada; la URL pública sirve para algo siempre prendido. Si exponés la URL, la firma es obligatoria.
- **Hilos.** Responder en un hilo (`thread_ts`) mantiene limpio el canal cuando el agente tarda o conversa.

## Siguiente paso
`ejemplos/verificar-firma/`.

## Ver también
- [Cloudflare Tunnel](../cloudflare-tunnel/README.md)
