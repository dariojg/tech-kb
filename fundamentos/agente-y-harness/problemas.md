# Agente y harness · Fallas típicas de los agentes

| Falla | Causa probable | Qué hacer |
|---|---|---|
| Da vueltas sin terminar | no hay criterio claro de "terminado" ni límite de pasos | definir cómo se verifica el resultado y poner un máximo |
| Se pierde en tareas largas | el contexto se llenó y se perdió lo inicial | resumir, guardar notas en archivos, dividir la tarea |
| Hace algo que no debía | permisos demasiado amplios | mínimo privilegio, aprobación para lo sensible |
| Declara que terminó sin haberlo hecho | no verifica sus resultados | exigir una verificación objetiva (tests, comprobaciones) |
| Usa mal una herramienta | descripción ambigua | mejorar descripciones y mensajes de error |
| Costo imprevisto | muchas vueltas con contexto creciente | tope de pasos y de gasto; elegir modelos más chicos para pasos simples |
| Sigue instrucciones escondidas en un documento | inyección de instrucciones | tratar contenido externo como no confiable; permisos acotados |
| Resultados distintos en cada corrida | variación del muestreo y de las decisiones | bajar temperatura, fijar pasos, usar un flujo cuando el camino es conocido |
| Cuesta saber qué hizo | no hay registro | guardar cada pedido, resultado y decisión |
