# Conceptos de GitHub

## 1. Git y GitHub no son lo mismo
**Git** es el programa local que guarda el historial de cambios de una carpeta. **GitHub** es un servicio que aloja copias de ese historial y suma herramientas para colaborar. Git funciona sin GitHub.

## 2. Ideas de Git
- **Repositorio:** una carpeta con su historial.
- **Commit:** una foto del estado con un mensaje.
- **Rama:** una línea paralela de trabajo; `main` es la principal.
- **Remoto:** otra copia del repositorio (`origin` por convención).
- **Clonar, empujar (`push`), traer (`pull`)**.

El ejemplo `ejemplos/flujo-local/` recorre el ciclo completo con un remoto local: clonar, crear una rama, commitear, empujarla, integrarla en `main` con un commit de integración (lo que hace el botón de merge de un pull request) y comprobar que otra persona que clona ve el resultado.

## 3. Lo que agrega GitHub
- **Pull request:** propuesta de integrar una rama, con revisión y comentarios.
- **Issues:** tareas y problemas.
- **Actions:** automatizaciones que corren ante eventos (ver sección 6).
- **Permisos:** quién lee, quién escribe.

## 4. Autenticarte
**SSH:** generás un par de claves; la pública va a GitHub (Settings → SSH keys) y la privada queda en tu máquina. Las instrucciones de GitHub generan una clave ECDSA de 384 bits (`ssh-keygen -t ecdsa -b 384`) y reservan ed25519 para claves de hardware. Probás con `ssh -T git@github.com`. La clave privada **nunca** se comparte ni se sube.

**HTTPS con token:** un token de acceso personal reemplaza a la contraseña. Los tokens de granularidad fina limitan el acceso a repositorios concretos y a permisos específicos; **solo sirven por HTTPS, no por SSH**. Preferí el permiso mínimo y con vencimiento.

## 5. Qué va y qué no al repositorio
Va: código, configuración, documentación, flujos exportados. **No va:** claves, tokens, `.env`, datos privados. Un secreto subido queda en el historial aun si lo borrás después: hay que revocarlo. Usá `.gitignore`. Es el mismo criterio que el ejemplo de n8n, que exporta flujos sin credenciales.

## 6. GitHub Actions
Un archivo YAML en `.github/workflows/` define cuándo corre y qué hace:
```yaml
on:
  push:
    branches: [main]
  pull_request:
jobs:
  probar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - run: python3 probar.py
```
`on` son los disparadores, `jobs` los trabajos, `steps` los pasos; `uses` toma una acción ya hecha (`actions/checkout` descarga tu código) y `run` ejecuta un comando. En `ejemplos/flujo-local/ci.yml` hay un ejemplo cuya estructura se validó como YAML.

Cuidado: Actions puede usar secretos y correr código. No pongas secretos en el texto del flujo: se guardan en la configuración del repositorio.

## 7. Con agentes
Un agente de código trabaja sobre un repositorio: crea una rama, hace commits, abre un pull request. La regla de oro es que **vos revisás el cambio antes de integrarlo**. Ramas y pull requests son el mecanismo de aprobación humana más natural para trabajo de agentes.

## Siguiente paso
`ejemplos/flujo-local/`.
