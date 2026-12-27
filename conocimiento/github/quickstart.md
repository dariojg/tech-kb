# Quick start: Git y GitHub

Objetivo: entender el ciclo clonar, rama, commit, push e integrar, y subir tu primer repositorio.

## 1. Hola mundo local, sin cuenta
```bash
cd conocimiento/github/ejemplos/flujo-local
./flujo.sh
```
Recorre el ciclo completo contra un repositorio local temporal y muestra el historial con la rama que se separa y se une.

## 2. Tu primer repositorio en GitHub
1. Creá una cuenta en https://github.com y un repositorio vacío.
2. Configurá tu identidad (una vez):
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu@correo"
```
3. En tu carpeta:
```bash
git init -b main
git add .
git commit -m "Primer commit"
git remote add origin git@github.com:TU_USUARIO/TU_REPO.git
git push -u origin main
```

## 3. Autenticación por SSH
```bash
ssh-keygen -t ecdsa -b 384 -C "tu@correo"
cat ~/.ssh/id_ecdsa.pub      # pegala en Settings → SSH keys de GitHub
ssh -T git@github.com
```

## Siguiente paso
`conceptos.md`.
