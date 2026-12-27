# Referencia de GitHub

## Comandos de Git
```bash
git clone <url>            copiar un repositorio
git switch -c <rama>       crear y pasar a una rama
git add <archivo>          preparar cambios
git commit -m "mensaje"    guardar
git push -u origin <rama>  subir (la primera vez fija el seguimiento)
git pull                   traer cambios
git merge --no-ff <rama>   integrar con commit de integración
git log --oneline --graph  historial
git ls-remote --heads origin  ramas del remoto
```

## SSH
```bash
ssh-keygen -t ecdsa -b 384 -C "tu@correo"
ssh -T git@github.com
```
La clave pública (`.pub`) se agrega en Settings → SSH keys.

## Tokens
De granularidad fina: repositorios y permisos concretos, con vencimiento; solo HTTPS.

## Actions
Archivo en `.github/workflows/*.yml`. Claves: `name`, `on`, `jobs.<id>.runs-on`, `steps` (`uses`, `run`, `with`). Acción de descarga: `actions/checkout@v6`.
