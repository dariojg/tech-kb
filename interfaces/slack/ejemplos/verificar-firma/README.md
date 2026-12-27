# Receptor de eventos con verificación de firma

## Escenario
Tu agente debe reaccionar cuando mencionan al bot en Slack. Antes de procesar nada, tiene que comprobar que la petición viene de Slack y responder rápido.

## Archivos
- `slack_eventos.py`: `firma_valida`, `publicar` (`chat.postMessage`) y un receptor HTTP que atiende el desafío y los eventos.
- `probar.py`: pruebas locales sin cuenta de Slack.

## Correr las pruebas
```bash
python3 probar.py
```
Salida:
```text
vector de la documentacion: True
cuerpo alterado: False
6 minutos despues: False
desafio: (200, 'abc123')
evento: (200, '')
firma de otro secreto: (401, '')
eventos recibidos por el handler: [{'type': 'app_mention', 'text': 'hola bot'}]
postMessage: {'ok': True, 'channel': 'C123', 'ts': '1.0'}
lo que recibio la API: [('/api/chat.postMessage', 'Bearer xoxb-token-de-prueba', {'channel': 'C123', 'text': 'Hola'})]
```

## Qué demuestra cada línea
1. **Vector de la documentación:** el ejemplo oficial de Slack (secreto, marca de tiempo, cuerpo y firma) se valida correctamente: la implementación es fiel al algoritmo.
2. **Cuerpo alterado / seis minutos:** dos formas de ataque rechazadas.
3. **Desafío:** el receptor devuelve el `challenge`.
4. **Evento y firma de otro secreto:** el evento firmado bien pasa (200); el firmado con otro secreto se rechaza (401).
5. **postMessage:** el pedido sale con el token en `Authorization: Bearer` y el cuerpo JSON esperado (contra un simulador).

## Usarlo con Slack real
1. Creá una app en https://api.slack.com/apps, con los alcances `app_mentions:read` y `chat:write`.
2. Copiá el Signing Secret y el token de bot.
3. ```bash
   export SLACK_SIGNING_SECRET=...
   python3 slack_eventos.py        # escucha en 127.0.0.1:3001
   ```
4. Exponé el puerto (*Cloudflare Tunnel*) y pegá la URL en "Event Subscriptions". Slack enviará el desafío.

## Variaciones
- Ante `app_mention`, respondé con `publicar(...)` en un hilo (`thread_ts`).
- Cambiá a Socket Mode para no necesitar URL pública.
- Procesá el evento en un hilo aparte para que el 200 salga antes de trabajar.

## Ver también
- [Cloudflare Tunnel](../../../cloudflare-tunnel/README.md)
