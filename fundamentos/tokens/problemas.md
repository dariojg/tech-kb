# Tokens · Trampas comunes

| Situación | Qué pasa | Qué hacer |
|---|---|---|
| Comparar tokens entre proveedores | cada tokenizador cuenta distinto | medir con el contador de cada uno |
| Presupuestar por cantidad de palabras | el español y otros idiomas dan más tokens por palabra | medir una muestra real |
| Pedirle contar letras o dígitos | falla porque no ve letras | usar código o verificar a mano |
| Pegar tablas, JSON o logs enormes | consumen muchos tokens por los símbolos repetidos | resumir o filtrar antes |
| Olvidar que la salida también cuenta | entrada + salida comparten la ventana y ambas se cobran | limitar la longitud de la salida cuando haga falta |
| Asumir que el espacio no importa | `" hola"` y `"hola"` son tokens distintos | cuidar el formato cuando se hace comparación exacta |
