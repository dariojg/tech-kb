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

## 7. Un recorrido completo, paso a paso
Objetivo: que un bot de Telegram llame a un webhook de tu n8n local.

1. **Sin túnel** (el problema): Telegram solo puede enviar a una URL HTTPS pública. Tu n8n escucha en `localhost:5678`: no existe para el resto de internet.
2. **Instalás `cloudflared`** (un solo binario) y verificás con `cloudflared --version`.
3. **Creás un túnel con nombre** y lo asociás a un nombre de dominio tuyo: `login`, `create`, `route`.
4. **Lo ponés en marcha** apuntando al servicio local: `cloudflared tunnel run --url http://localhost:5678 mi-n8n`. El programa abre conexiones salientes hacia Cloudflare y queda esperando.
5. **Le decís a n8n cuál es su dirección pública** (`WEBHOOK_URL`), para que muestre y registre URLs que Telegram sí pueda alcanzar.
6. **Registrás el webhook** en Telegram con esa URL.
7. **Funciona así:** Telegram envía a `https://n8n.tu-dominio.com/...` → llega a Cloudflare → viaja por la conexión que `cloudflared` abrió hacia afuera → entra a tu n8n local. En ningún momento abriste un puerto en tu router.
8. **Cuando termines**, detenés `cloudflared` y la dirección deja de existir.

## 8. Decisiones y trampas de diseño
- **Qué exponer: lo mínimo.** El túnel publica un servicio entero. Si publicás n8n sin más, el editor queda accesible desde internet. Lo que debe ser público son los **webhooks concretos**; el editor, no.
- **Estable o temporal.** Un webhook registrado en Telegram o Slack guarda una URL. Si esa dirección cambia en cada arranque, el servicio externo sigue llamando a la anterior y "deja de funcionar" sin error visible. Para algo que debe durar, un túnel con nombre y dominio propio.
- **El túnel no reemplaza la autenticación.** Cloudflare filtra tráfico malicioso general, pero una petición válida llega hasta tu servicio. La verificación de quién llama (secreto de Telegram, firma de Slack) la tenés que hacer vos.
- **Prendido solo cuando se necesita.** Mientras el túnel esté arriba, tu servicio es alcanzable. Para pruebas, abrilo y cerralo; para producción, pensá en un servidor que no sea tu notebook.
- **Tu notebook no es un servidor.** Si se apaga o cambia de red, el túnel cae. Para algo que debe estar siempre disponible, ver `propuesta-red-local.md` del proyecto de la materia (servidor propio).
- **Consultá las condiciones del servicio.** Qué se puede hacer con una cuenta gratuita y qué no está en la documentación de Cloudflare, y cambia: leela antes de depender de esto.

## Siguiente paso
`ejemplos/exponer-n8n/`.
