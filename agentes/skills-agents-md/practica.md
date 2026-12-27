# Práctica de skills y AGENTS.md

## Ejercicios
**1.** Escribí un `AGENTS.md` para una carpeta tuya con tres reglas. Abrila con dos agentes distintos y comprobá que ambos las respetan.
**2.** Instalá `skills-ref` y validá `ejemplos/skill-ficha-de-problema/ficha-de-problema`.
<details><summary>Pista</summary>El comando se llama `agentskills validate`.</details>
**3.** Rompé la skill de tres maneras (nombre con mayúsculas, sin descripción, carpeta con otro nombre) y leé cada error.
**4.** Corré `agentskills to-prompt` y explicá qué ve el agente en el nivel de descubrimiento.
**5.** Copiá la skill a `~/.claude/skills/` y pedí "ayudame a definir mi problema". Después probá con una consigna que no tenga nada que ver: ¿se activa?
**6.** Reescribí la descripción de forma vaga ("ayuda con fichas"). ¿Cambia cuándo se activa?
**7.** Escribí tu propia skill para algo que repetís (con un script que compruebe el resultado).
**8.** Hacé que un `CLAUDE.md` importe a `AGENTS.md` con `@AGENTS.md`.

## Proyecto integrador
Tres skills encadenadas para tu problema (por ejemplo: definir el problema, elegir con una matriz, planificar), cada una con un script de verificación, más un `AGENTS.md` que explique cuándo usar cada una. Probalas en dos agentes distintos.

## Autoevaluación
- ¿Qué va en AGENTS.md y qué en una skill?
- ¿Qué ve el agente de una skill antes de activarla?
- ¿Por qué la descripción es la parte más importante?
- ¿Por qué verificar con un script en vez de pedirle al modelo que revise?
- ¿Qué riesgo trae instalar skills de terceros?
