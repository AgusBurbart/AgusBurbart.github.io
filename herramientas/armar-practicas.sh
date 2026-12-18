#!/usr/bin/env bash
# Arma las prácticas de frontend dentro del sitio.
#
#   bash herramientas/armar-practicas.sh <repo-de-practicas> <destino>
#
# <repo-de-practicas> es un clon de AgusBurbart/entregar-tarea-silicon-misiones
# y <destino> suele ser dist/practicas. Lo corre GitHub Actions en cada deploy;
# en tu compu necesitás Node 22 o más nuevo.
set -euo pipefail

ORIGEN="$(cd "$1" && pwd)"
mkdir -p "$2"
DESTINO="$(cd "$2" && pwd)"

# Contador de caracteres: HTML, CSS y JavaScript, sin build.
cp -r "$ORIGEN/contador-de-caracter" "$DESTINO/contador-de-caracteres"

# Generador de contraseñas: React con Vite, publicado en una subcarpeta.
(
  cd "$ORIGEN/password-generator-react"
  npm ci --no-audit --no-fund
  npx vite build --base=/practicas/generador-de-contrasenas/
)
cp -r "$ORIGEN/password-generator-react/dist" "$DESTINO/generador-de-contrasenas"

# Juego de memoria: Next.js exportado como sitio estático. La configuración de
# exportación se escribe solo en esta copia; el repo de prácticas no cambia.
(
  cd "$ORIGEN/memory-game-next"
  cat > next.config.mjs <<'CONFIG'
/** @type {import('next').NextConfig} */
export default { output: "export", basePath: "/practicas/juego-de-memoria" };
CONFIG
  npm ci --no-audit --no-fund
  npx next build
)
cp -r "$ORIGEN/memory-game-next/out" "$DESTINO/juego-de-memoria"

echo "Prácticas listas en $DESTINO"
