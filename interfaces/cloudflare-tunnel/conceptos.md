# Conceptos de Cloudflare Tunnel

## 1. El problema
Un webhook es una URL que **otro servicio llama**. Telegram solo envía mensajes a una URL HTTPS pública; Slack también, si no usás un modo sin URL. Una máquina detrás de un router doméstico o de una red universitaria no tiene esa dirección.

## 2. Cómo lo resuelve
`cloudflared` corre en tu máquina y abre conexiones **solo salientes** hacia Cloudflare (la documentación indica cuatro conexiones a dos centros de datos). Cloudflare recibe el tráfico público y lo manda por esas conexiones al servicio local. Por eso:
- no se abren puertos entrantes ni se necesita IP pública;
- el tráfico pasa por la red de Cloudflare, con sus protecciones (WAF y mitigación de ataques de denegación de servicio);
- podés configurar el firewall para permitir solo conexiones salientes.

```text
Telegram ──HTTPS──► Cloudflare ◄──conexión saliente── cloudflared ──► n8n (localhost:5678)
```

## 3. Dos usos
**Túnel con nombre (recomendado para algo estable).** Requiere una cuenta de Cloudflare y un dominio gestionado allí. Los comandos del programa, que se ven en su ayuda: `login` (autenticarse), `create` (crear el túnel), `route` (qué dominio va a este túnel), `run` (ponerlo en marcha), `list`, `info`, `delete`.

**Túnel temporal con `--url`.** La bandera `--url` conecta con un servicio web local (`http://localhost:8080` por defecto). La documentación leída para esta ficha no describe las condiciones ni los límites de la variante sin cuenta: consultá la página de Tunnel antes de usarla, y no la tomes como permanente (la dirección pública puede cambiar en cada arranque, y entonces el webhook registrado en Telegram o Slack deja de servir).

## 4. Qué cambia en n8n
n8n debe saber su dirección pública para construir bien las URL de los webhooks. La documentación de instalación menciona la variable `WEBHOOK_URL` (y `N8N_PROXY_HOPS=1` cuando hay un proxy delante). Sin eso, n8n muestra URL con `localhost` que ningún servicio externo puede alcanzar.

## 5. Seguridad: lo más importante
Publicar un túnel **expone tu servicio a todo internet**. Pensá antes:
- **Qué exponés.** El editor de n8n completo no debería quedar público; solo lo que tiene que recibir llamadas (los webhooks). Usá una ruta o un dominio específico y autenticación.
- **Autenticación en el origen.** La documentación señala que la protección de Cloudflare no reemplaza la validación en el servicio: la URL pública llega hasta él. Verificá los secretos de Telegram (`X-Telegram-Bot-Api-Secret-Token`) y la firma de Slack (`X-Slack-Signature`).
- **Qué puede ejecutar.** Si el flujo expuesto tiene nodos que ejecutan comandos o escriben archivos, un atacante que alcance el webhook los activa.
- **Cuánto cuesta.** Un chat público con un modelo de pago detrás es un riesgo de gasto.
- **Apagalo** cuando no lo uses.
- En una red universitaria, revisá las políticas antes de abrir un túnel.

## 6. Alternativas
Para la red de la cátedra, la propuesta exploratoria de `propuesta-red-local.md` del proyecto de la materia considera Tailscale. Para una URL pública rápida de prueba existen otras herramientas; la elección depende de si necesitás estabilidad, un dominio propio y control de acceso.

## Siguiente paso
`ejemplos/exponer-n8n/`.
