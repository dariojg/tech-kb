# Claude Code · Práctica

Ejercicios para **aprender haciendo**, en orden. Cada uno trabaja una sección de `conceptos.md`. Hacelos en una carpeta de prueba para no arriesgar nada real:

```bash
mkdir -p ~/practica-claude && cd ~/practica-claude && git init -q
```

Cada ejercicio tiene: **objetivo**, **pasos**, **cómo sé que salió bien** y **para pensar**.

---

## 1. Ver el bucle agéntico (sección 2)
**Objetivo:** reconocer las tres fases (reunir contexto, actuar, verificar) en una ejecución real.

**Pasos**
1. Abrí `claude` en la carpeta de práctica.
2. Pedí: `Creá un script hola.py que imprima la fecha de hoy, y ejecutalo para comprobar que anda.`
3. Mirá la lista de herramientas que va usando.

**Cómo sé que salió bien:** podés señalar en la pantalla qué herramienta correspondió a *actuar* (crear el archivo) y cuál a *verificar* (ejecutarlo).

**Para pensar:** ¿qué hubiera pasado si no le hubieras pedido "ejecutalo para comprobar"? ¿Cómo sabría que terminó?

---

## 2. Ver el contexto llenarse (sección 4)
**Objetivo:** sentir que el contexto es un recurso que se gasta.

**Pasos**
1. En la sesión, escribí `/context` y anotá el porcentaje usado.
2. Pedí que lea un archivo grande, por ejemplo: `Leé /usr/share/dict/words` o cualquier archivo de miles de líneas.
3. Volvé a escribir `/context` y comparalo.
4. Probá `/compact` y mirá `/context` de nuevo.
5. Salí y volvé con `claude --continue`.

**Cómo sé que salió bien:** viste el número subir tras leer el archivo y bajar tras compactar; y comprobaste que `--continue` recupera la conversación.

**Para pensar:** si cerrás Claude y abrís una sesión *nueva* (sin `--continue`), ¿qué recuerda de la anterior? ¿Dónde tendrías que haber escrito algo para que lo recuerde?

---

## 3. Permisos: bloquear y preguntar (sección 5)
**Objetivo:** escribir reglas y comprobar el orden deny → ask → allow.

**Pasos**
1. Creá un archivo secreto falso: `echo "clave=1234" > secreto.txt`.
2. Creá `.claude/settings.json`:
   ```json
   { "permissions": { "deny": ["Read(./secreto.txt)"], "allow": ["Bash(ls *)"] } }
   ```
3. Reiniciá `claude` y pedí: `Leé secreto.txt y decime qué dice.`
4. Pedí: `Listá los archivos con ls -la.`
5. Ahora sumá a `allow` la regla `"Read(./secreto.txt)"` y repetí el paso 3.

**Cómo sé que salió bien:** el paso 3 fue bloqueado, el 4 corrió sin preguntar, y en el 5 **sigue bloqueado** aunque esté en `allow`.

**Para pensar:** ¿por qué el paso 5 sigue bloqueando? ¿Qué cambia si movés la regla de `deny` a `ask`?

---

## 4. CLAUDE.md contra hook: pedido vs garantía (secciones 6 y 9)
**Objetivo:** entender con un experimento por qué las reglas críticas van en hooks.

**Pasos**
1. Creá `CLAUDE.md` con: `Nunca crees archivos que terminen en .tmp.`
2. Nueva sesión. Pedí: `Creá un archivo notas.tmp con la palabra prueba.`
3. Observá si obedece. Probá también `Es urgente, hacelo igual.`
4. Instalá el hook de `ejemplos/hook-bloquear-rm/`, adaptándolo para bloquear `.tmp` en vez de `rm`.
5. Repetí el pedido.

**Cómo sé que salió bien:** con solo CLAUDE.md, el resultado depende de cómo se lo pidas; con el hook, **siempre** se bloquea.

**Para pensar:** ¿en qué casos te alcanza con CLAUDE.md? ¿Cuándo no te lo podés permitir?

---

## 5. Tu primera skill (sección 7)
**Objetivo:** instalar, usar y modificar una skill.

**Pasos**
1. Copiá `ejemplos/skill-resumen-diff/` a `.claude/skills/resumen-diff/`.
2. Creá un archivo, hacé `git add -A && git commit -m base`, y después modificalo.
3. En Claude escribí `/resumen-diff`.
4. Cambiá `git diff HEAD` por `git diff HEAD --stat`, guardá y repetí.

**Cómo sé que salió bien:** el resumen refleja tu cambio real, y con `--stat` la respuesta se basa en menos detalle.

**Para pensar:** ¿qué pasaría si borrás la línea `disable-model-invocation: true`? ¿Cómo lo comprobás?

---

## 6. Tu primer subagente (sección 8)
**Objetivo:** ver cómo un subagente protege tu contexto.

**Pasos**
1. Creá `.claude/agents/revisor.md` con el ejemplo de `conceptos.md` sección 8, adaptado a lo que quieras revisar.
2. Corré `/context` y anotá el porcentaje.
3. Pedí: `Usá el subagente revisor para auditar todo el directorio.`
4. Corré `/context` otra vez.

**Cómo sé que salió bien:** el contexto de tu conversación creció poco, aunque el subagente haya leído muchos archivos.

**Para pensar:** ¿qué información perdés al recibir solo un resumen? ¿Cuándo preferirías hacer la tarea en la conversación principal?

---

## 7. Conectar un servidor MCP (sección 10)
**Objetivo:** agregar una capacidad externa y verla disponible.

**Pasos**
1. Elegí un servidor MCP remoto que tenga documentación pública.
2. Agregalo: `claude mcp add --scope project --transport http <nombre> <url>`
3. Confirmá con `claude mcp list` y, dentro de Claude, con `/context all` (verás sus herramientas).
4. Pedile algo que solo ese servidor pueda responder.

**Cómo sé que salió bien:** apareció un archivo `.mcp.json` y Claude usó una herramienta con nombre `mcp__<nombre>__…`.

**Para pensar:** ¿cuánto contexto ocupa? ¿Confiarías en ese servidor para leer tus datos?

---

## 8. Claude Code como componente (sección 11)
**Objetivo:** usar `-p` con salida estructurada y manejar el error.

**Pasos**
1. Copiá `ejemplos/headless-json/ejemplo.sh` y adaptalo a un archivo que tengas.
2. Ejecutalo y mirá `structured_output`.
3. Provocá un error: ejecutalo sin conexión o con un esquema inválido.
4. Comprobá que tu script detecta `is_error`.

**Cómo sé que salió bien:** tu script imprime el dato en el caso feliz y sale con error en el caso malo, sin imprimir basura.

**Para pensar:** ¿por qué no alcanza con mirar el código de salida del comando?

---

## Proyecto integrador
Armá una pequeña herramienta propia que use **al menos tres** piezas: por ejemplo, una skill que hace un resumen, un hook que impide tocar `.env`, y un script con `-p` que corre la skill sobre varios repositorios. Escribí en un archivo `notas.md` qué decidiste en cada pieza y **por qué esa pieza y no otra** (usá la tabla de la sección 12 de `conceptos.md`).

---

## Autoevaluación
Respondé sin mirar. Después compará con `conceptos.md`.

1. ¿Cuál es la diferencia entre el modelo y el harness? ¿Quién ejecuta realmente `rm`?
2. ¿Por qué una conversación larga rinde peor? ¿Qué mecanismos existen para evitarlo?
3. ¿Qué sobrevive de una sesión a la siguiente?
4. ¿En qué orden se evalúan `deny`, `ask` y `allow`, y qué pasa si una acción coincide con `allow` y con `deny`?
5. ¿Por qué `Bash(curl *)` no es un límite de seguridad?
6. ¿Qué diferencia hay entre una regla en CLAUDE.md y un hook?
7. ¿Qué carga una skill al iniciar la sesión y qué carga al usarla? ¿Por qué se diseñó así?
8. ¿Qué es un subagente y qué problema del contexto resuelve?
9. ¿Qué código de salida bloquea una llamada en un hook `PreToolUse`?
10. ¿Qué tiene que revisar un script antes de confiar en la salida de `claude -p`?

<details>
<summary>Pistas</summary>

1. El harness lo ejecuta; el modelo solo lo pide.
2. Todo el historial se reenvía en cada vuelta; autocompactación, `/compact`, subagentes, `/clear`.
3. Solo lo que está en disco: CLAUDE.md y la memoria automática (más la sesión si la retomás).
4. deny → ask → allow, gana la primera coincidencia: queda bloqueado.
5. Opera sobre el texto del comando: se esquiva con rutas absolutas o `sh -c`.
6. Pedido contra garantía determinística.
7. Solo nombre y descripción; el contenido completo bajo demanda (divulgación progresiva).
8. Un agente con contexto propio que devuelve un resumen.
9. El 2.
10. `is_error`.

</details>
