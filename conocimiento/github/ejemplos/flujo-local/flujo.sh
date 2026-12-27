#!/usr/bin/env bash
# Flujo basico de Git y GitHub contra un "remoto" local (repositorio bare) en una carpeta temporal.
set -euo pipefail
T=$(mktemp -d)
git init -q --bare -b main "$T/remoto.git"
git clone -q "$T/remoto.git" "$T/ana" 2>/dev/null
cd "$T/ana"
git config user.name "Ana"; git config user.email "ana@example.com"
echo "# Proyecto" > README.md
git add README.md && git commit -q -m "Primer commit"
git push -q origin HEAD:main
echo "== rama de trabajo"
git switch -q -c cambio-titulo
echo "Descripcion del proyecto" >> README.md
git commit -qam "Agrega descripcion"
git push -q -u origin cambio-titulo
echo "== ramas en el remoto"; git ls-remote --heads origin | awk '{print $2}'
echo "== integrar (lo que hace el boton Merge de un pull request)"
git switch -q main && git merge -q --no-ff cambio-titulo -m "Integra cambio-titulo"
git push -q origin main
echo "== historial"; git log --oneline --graph
echo "== otra persona clona y ve lo mismo"
git clone -q "$T/remoto.git" "$T/beto" && cat "$T/beto/README.md"
rm -rf "$T"
