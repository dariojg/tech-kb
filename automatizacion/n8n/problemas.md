# Problemas conocidos de n8n

## npm 12: n8n no arranca por `sqlite3`
**Síntoma:** al arrancar, `SQLite package has not been found installed` y cinco reintentos fallidos.
**Causa:** el npm usado (12.2.3) bloquea los scripts de instalación de los paquetes que no están aprobados. `npm install n8n` avisa que 14 paquetes quedaron bloqueados, entre ellos `sqlite3` e `isolated-vm`. `n8n --version` responde igual, así que parece que todo anda.
**Solución probada:**
```bash
npm install-scripts approve sqlite3 isolated-vm
npm rebuild sqlite3 isolated-vm
```
Después arrancó, `/healthz` dio 200 y los flujos se ejecutaron.

## Execute Command "no existe"
**Síntoma:** `Unrecognized node type: n8n-nodes-base.executeCommand`.
**Causa:** desde n8n 2.0 el nodo está en la lista por defecto de `NODES_EXCLUDE`.
**Solución:** `NODES_EXCLUDE='[]'` al arrancar o al ejecutar. Si definís `NODES_EXCLUDE` con otra lista, reemplaza la de fábrica.
**Seguridad:** el nodo corre comandos en tu máquina. Habilitalo solo si los flujos son tuyos.

## Versión de Node fuera del rango documentado
La documentación pide Node 20.19 a 24.x. Con Node 26 la instalación, el arranque y la ejecución del flujo de ejemplo funcionaron, pero no es una combinación soportada; ante errores raros, probá con Node 24.

## El flujo importado ejecuta con otro id
`n8n import:workflow` asigna un id si el JSON no trae uno. El ejemplo trae `"id": "flujoBasico0001"` para poder ejecutarlo con `n8n execute --id=`.

## Un solo proceso por carpeta de datos y por puerto
Si el puerto 5678 está ocupado, usá `N8N_PORT`. Dos instancias no deben compartir `N8N_USER_FOLDER`.
