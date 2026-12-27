# Hook que bloquea `rm`: una garantía que no depende de que el modelo se acuerde

## El escenario
Le pedís a Claude una tarea larga ("limpiá el proyecto y reorganizá las carpetas") y para que no te interrumpa con preguntas lo dejás en modo `acceptEdits`. Funciona, pero hay un miedo razonable: **¿y si borra algo que no debía?**

Podrías escribir en `CLAUDE.md` "nunca uses `rm`". El problema es que eso es **un pedido**: el modelo casi siempre lo respeta, pero no hay garantía. Con un hook, la regla la aplica el programa, no el modelo.

## Qué hace
Cada vez que Claude intenta ejecutar un comando de shell, el hook lo inspecciona **antes de que corra**. Si empieza con `rm` (o lo tiene después de `;`, `&` o `|`), lo bloquea y le explica por qué.

## Cómo funciona por dentro
1. Claude decide usar la herramienta `Bash` con `rm -rf build/`.
2. El harness dispara el evento `PreToolUse` y le pasa al script un JSON por stdin:
   ```json
   { "tool_name": "Bash", "tool_input": { "command": "rm -rf build/" } }
   ```
3. El script lee ese comando con `jq` y decide:
   ```bash
   command=$(jq -r '.tool_input.command // empty')
   if echo "$command" | grep -qE '(^|[;&|] *)rm( |$)'; then
     echo "Bloqueado: no se permiten comandos rm" >&2
     exit 2
   fi
   exit 0
   ```
4. **El código de salida es la respuesta:** `2` significa "bloquear", y lo que escribiste en stderr se le muestra a Claude como motivo. `0` significa "seguí".
5. Claude lee el motivo y **cambia de estrategia**: por ejemplo, propone mover la carpeta a otra parte en vez de borrarla.

## Instalación
```bash
# 1. copiar el script al proyecto
mkdir -p .claude/hooks
cp no-rm.sh .claude/hooks/ && chmod +x .claude/hooks/no-rm.sh
```
```json
// 2. agregar a .claude/settings.json (fusionar con lo que ya tengas)
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/no-rm.sh" }
        ]
      }
    ]
  }
}
```
Necesita `jq` instalado. El `matcher: "Bash"` hace que el hook solo se dispare para esa herramienta.

## Probar el script sin abrir Claude
Podés simular lo que enviaría el harness:
```bash
echo '{"tool_input":{"command":"rm -rf build"}}' | ./no-rm.sh; echo "salida: $?"
# Bloqueado: no se permiten comandos rm
# salida: 2

echo '{"tool_input":{"command":"ls -la"}}' | ./no-rm.sh; echo "salida: $?"
# salida: 0
```
Esta es la forma normal de desarrollar hooks: se prueban como cualquier script, con entradas armadas a mano.

## Cómo se ve en una sesión
```text
> limpiá la carpeta build

Claude: voy a eliminar la carpeta build.
        ⏺ Bash(rm -rf build)
        ✗ Bloqueado: no se permiten comandos rm

Claude: No puedo usar rm. Si querés conservar una copia, puedo moverla con
        `mv build /tmp/build-viejo`. ¿Lo hago así?
```

## Variaciones
**Dar una alternativa en el mensaje**, para que Claude se reoriente solo:
```bash
echo "Bloqueado: no se permite rm. Mové los archivos a ./.papelera/ con mv." >&2
exit 2
```

**Bloquear más cosas** (por ejemplo `git push --force`):
```bash
if echo "$command" | grep -qE 'git push.*(--force|-f)( |$)'; then
  echo "Bloqueado: push forzado no permitido" >&2; exit 2
fi
```

## Límites
La detección es por texto, así que no atrapa `sudo rm`, `/bin/rm` ni `sh -c "rm …"`. Esto es parte de una advertencia más general: **ninguna regla basada en el texto de un comando de shell es un límite de seguridad**. Para protección real, combiná el hook con permisos (`deny`) y aislamiento (un contenedor, o un usuario sin acceso a lo valioso).

## Qué aprendiste con este ejemplo
Un hook convierte una **preferencia** en una **regla que se cumple siempre**. Se prueba como un script común, y el código de salida `2` es el mecanismo para bloquear.

Basado en: [Hooks](https://code.claude.com/docs/en/hooks). Concepto completo en los conceptos de *Claude Code*, sección 9.

## Ver también
- [Los conceptos de Claude Code](../../conceptos.md)
