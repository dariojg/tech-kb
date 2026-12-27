# Inspeccionar el agente de resumen

## Escenario
Tenés el agente de el ejemplo «agente-resumen» de *A2A (Agent2Agent)* y querés comprobar su tarjeta y su comportamiento antes de conectarlo a otro agente.

## Pasos
```bash
# 1. el agente
python servidor.py &

# 2. el inspector (sin abrir navegador, en el puerto 8099)
a2a-inspector --no-open --port 8099 -a localhost:9999
```
Salida:
```text
A2A Inspector is running at http://127.0.0.1:8099/?token=...
Press Ctrl+C to stop.
```
Abrí esa URL completa en el navegador.

## Qué mirar en la interfaz
1. **La tarjeta:** debería listar una interfaz JSON-RPC en `http://127.0.0.1:9999` y la habilidad `resumen`. Si algo no cumple la especificación, la validación lo marca.
2. **Chat:** enviá `Hola mundo. Esto es una prueba.` Debería volver una tarea completada con el artefacto `3... palabras`.
3. **Tráfico:** ahí ves la llamada `SendMessage` y la respuesta crudas.

## Variaciones
- Editá la petición en la pestaña de tráfico y cambiá el método a `message/send`: verás `Method not found`.
- Detené el agente y observá cómo informa el error de conexión.
- Probá con `--a2a-version 0.3` contra un agente de esa versión.

## Ver también
- [El ejemplo «agente-resumen» de A2A (Agent2Agent)](../../../a2a/ejemplos/agente-resumen/README.md)
