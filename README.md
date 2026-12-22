# Portafolio de Agustín Burbart

Mi sitio personal: proyectos, colaboraciones, cursos y contacto. Tiene un estilo arcade sutil y una paleta sacada de Misiones: verde monte, tierra colorada y el amarillo del sol.

Todo el contenido vive en un solo archivo, `contenido.json`. Un script de Python sin dependencias (`build.py`) arma el sitio en `dist/`, y GitHub Actions lo publica en GitHub Pages en cada push.

## Cómo agregar algo nuevo

Editá `contenido.json` y volvé a armar el sitio. Por ejemplo, un proyecto nuevo va dentro de `"proyectos"`:

```json
{
  "id": "control-de-gastos",
  "titulo": "Control de gastos",
  "tipo": "Aplicación web",
  "estado": "En desarrollo",
  "icono": "cartucho",
  "tono": "rio",
  "problema": "Qué problema resuelve, en una o dos oraciones.",
  "solucion": "Cómo lo resolviste.",
  "puntos": ["Una decisión o un dato concreto.", "Otro."],
  "stack": ["React", "TypeScript"],
  "links": [{"texto": "Ver el código", "url": "https://github.com/AgusBurbart/..."}]
}
```

- `icono`: uno de los sprites de `herramientas/sprites.py` (`calendario`, `libro`, `llave`, `balanza`, `tijera`, `grua`, `tonel`, `trofeo`, `cartucho`, `mate`). Si agregás uno nuevo, sumalo ahí.
- `tono` (opcional): color del fondo de la tapa, `tierra` o `rio`.
- `capturas` (opcional): en lugar del ícono, una o dos imágenes. Mirá el proyecto `turnos-online` como ejemplo. Guardalas en `assets/img/` en formato WebP.
- `privado: true` y `nota_privado`: para un repositorio que no es público.

Las prácticas de frontend van en `"practicas"`: cada una tiene un link para probarla (`demo`) y otro al código. Se arman en cada deploy desde el repo [entregar-tarea-silicon-misiones](https://github.com/AgusBurbart/entregar-tarea-silicon-misiones) con `herramientas/armar-practicas.sh`, y quedan en `/practicas/` dentro del sitio. Para sumar una nueva, agregala al script y a `contenido.json`.

Los cursos van en `"formacion"` (del más nuevo al más viejo), las colaboraciones en `"colaboraciones"` y los sitios para negocios en `"webs"`. Cuando actualices algo, cambiá también `"actualizado"` en `"sitio"`: es la fecha que muestra el pie y la que leen los buscadores.

Para sumar un CV, subí el PDF a `assets/` y poné su ruta en `"cv"` (por ejemplo `"cv": "cv.pdf"`); aparece un botón en la portada.

## Textos legales

La política de privacidad, la de cookies y los términos están en `legales.html`. Si los cambiás, actualizá `"legales_version"` en `contenido.json`: es la fecha de vigencia, y hace que el aviso vuelva a aparecer. Si sumás analíticas, un formulario o cualquier servicio externo, hay que contarlo ahí y pedir permiso antes de activar cookies.

## Verlo en tu compu

Necesitás Python 3.10 o más nuevo.

```bash
python build.py
python -m http.server 8000 --directory dist
```

Y entrás a http://localhost:8000.

## Publicarlo en GitHub Pages

1. Creá un repositorio público llamado `AgusBurbart.github.io` y subí esta carpeta a la rama `main`.
2. En el repositorio, entrá a **Settings > Pages** y en **Source** elegí **GitHub Actions**.
3. Cada push a `main` corre `.github/workflows/publicar.yml`: arma el sitio y lo publica en https://agustinburbart.dev.ar/ (también responde en https://agusburbart.github.io/).

Si el repositorio tiene otro nombre, el sitio queda en `https://agusburbart.github.io/<nombre>/`: cambiá `"url"` en `contenido.json` para que coincida.

Para usar un dominio propio, creá un archivo `CNAME` en la raíz con el dominio (por ejemplo `agustinburbart.com.ar`), configurá el DNS como indica GitHub y actualizá `"url"`.

## Estructura

```text
contenido.json      todo el texto del sitio
build.py            arma dist/ a partir del contenido
plantilla.html      el HTML base, con marcadores {{así}}
estilos.css         estilos (se insertan en el HTML al armar)
legales.html        privacidad, cookies y términos
app.js              aviso de privacidad, copiar el mail y el código secreto
assets/fonts/       Pixelify Sans y Atkinson Hyperlegible Next, con sus licencias (OFL)
assets/img/         escena en pixel art, capturas e imagen para compartir
assets/icons/       favicon e íconos
herramientas/       generadores de las imágenes en pixel art
```

## Imágenes

La escena de la portada, los íconos del sitio y los sprites se generan con código:

```bash
pip install pillow
python herramientas/pixelart.py
```

La imagen que aparece al compartir el link (`assets/img/og.png`) se arma desde `herramientas/og.html`:

```bash
pip install playwright
playwright install chromium
python herramientas/og.py
```

## Calidad

Medido con Lighthouse 12 el 18 de diciembre de 2026, en celular y en escritorio: 100 en rendimiento, accesibilidad, buenas prácticas y SEO. axe-core (WCAG 2.2 AA) no encuentra errores.

- HTML semántico, enlace para saltar al contenido, foco visible y contraste AA en todos los textos.
- Las animaciones se apagan si el sistema pide reducir el movimiento.
- Fuentes propias en WOFF2 (46 KB entre las dos), CSS en línea y casi nada de JavaScript.
- Metadatos para buscadores y redes: descripción, Open Graph, datos estructurados (`ProfilePage`), `sitemap.xml` y `robots.txt`.

Hay un código secreto. Si jugaste a algo de Konami, ya sabés cuál es.
