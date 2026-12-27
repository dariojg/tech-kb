# Hook que bloquea `rm`

Muestra que un hook es **determinístico**: se ejecuta siempre, sin que Claude decida (a diferencia de una línea en CLAUDE.md).

**Uso:** copiar `no-rm.sh` a `.claude/hooks/` del proyecto (con permiso de ejecución) y fusionar `settings.json` en `.claude/settings.json`. Requiere `jq`.

**Estado:** el script se probó a mano con entradas simuladas (ver abajo). **No se probó dentro de una sesión real de Claude Code.**

```bash
echo '{"tool_input":{"command":"rm -rf x"}}' | ./no-rm.sh; echo $?   # 2, mensaje en stderr
echo '{"tool_input":{"command":"ls -la"}}'   | ./no-rm.sh; echo $?   # 0
```
Basado en: https://code.claude.com/docs/en/hooks (consultada 2026-12-27).

**Límites conocidos:** detecta `rm` al inicio del comando o después de `;`, `&` o `|`. No detecta `sudo rm`, `/bin/rm` ni variantes con `sh -c`: coincide con la advertencia de que las reglas sobre Bash no son un límite de seguridad.
