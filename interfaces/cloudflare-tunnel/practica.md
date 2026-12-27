# Práctica de Cloudflare Tunnel

## Ejercicios
**1.** Descargá `cloudflared` y verificá la versión.
**2.** Leé `cloudflared tunnel --help` y escribí con tus palabras qué hace cada comando.
**3.** Con una cuenta propia y un dominio, creá un túnel con nombre hacia un servidor de prueba que solo devuelva un texto.
**4.** Cambiá a n8n: publicá solo un webhook de prueba y comprobá con `curl` desde otra red (por ejemplo, tu teléfono con datos).
**5.** Configurá `WEBHOOK_URL` y verificá que n8n muestre la URL pública en el nodo Webhook.
**6.** Intentá abrir el editor de n8n desde afuera. ¿Quedó expuesto? Si sí, cerralo.
**7.** Agregá autenticación al webhook y probá con y sin credencial.
**8.** Escribí el plan de qué hacés si la URL cambia o el túnel cae.

## Proyecto integrador
Un flujo de n8n alcanzable desde internet con un único webhook protegido por un secreto, con una nota de riesgos (qué expone, qué puede ejecutar, cómo se apaga).

## Autoevaluación
- ¿Por qué no hay que abrir puertos?
- ¿Qué parte de la protección es de Cloudflare y cuál tuya?
- ¿Qué pasa con un webhook registrado si la URL pública cambia?
- ¿Por qué el editor de n8n no debería quedar público?
