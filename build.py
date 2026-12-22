"""Arma el sitio a partir de contenido.json.

    python build.py

Lee contenido.json, plantilla.html, estilos.css y app.js, y escribe el sitio
listo para publicar en dist/. Solo usa la biblioteca estándar de Python.
Para sumar un proyecto, un curso o una colaboración, editá contenido.json
y volvé a correr este script.
"""
import json
import shutil
import sys
from datetime import date
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "herramientas"))
from sprites import SPRITES, a_svg_paths, validar  # noqa: E402

DIST = RAIZ / "dist"
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def e(texto):
    """Escapa texto para HTML (también comillas, para atributos)."""
    return escape(str(texto), quote=True)


def icono(nombre, color=None):
    estilo = f' style="color:{e(color)}"' if color else ""
    return f'<svg aria-hidden="true" focusable="false"{estilo}><use href="#s-{e(nombre)}"/></svg>'


def simbolos():
    partes = []
    for nombre in SPRITES:
        extra = {"x": "currentColor"} if nombre == "jugador" else None
        ancho, alto, paths = a_svg_paths(nombre, extra)
        cuerpo = "".join(f'<path fill="{c}" d="{d}"/>' for c, d in paths)
        partes.append(f'<symbol id="s-{nombre}" viewBox="0 0 {ancho} {alto}" shape-rendering="crispEdges">{cuerpo}</symbol>')
    return "\n".join(partes)


def lista(items, clase, etiqueta=None):
    clase_attr = f' class="{clase}"' if clase else ""
    aria = f' aria-label="{e(etiqueta)}"' if etiqueta else ""
    return f"<ul{clase_attr}{aria}>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def enlaces(links, contexto=None):
    """Botones de enlace. El contexto (oculto a la vista) aclara a los lectores
    de pantalla de qué proyecto es cada "Ver el código"."""
    if not links:
        return ""
    extra = f'<span class="sr">: {e(contexto)}</span>' if contexto else ""
    botones = "".join(f'<a class="boton" href="{e(l["url"])}">{e(l["texto"])}{extra}</a>' for l in links)
    return f'<p class="enlaces">{botones}</p>'


def clase_insignia(estado):
    estado = estado.lower()
    if "desarrollo" in estado or "curso" in estado:
        return "desarrollo"
    if "nota" in estado or "/" in estado:
        return "nota"
    return "privado"


# ---------- Secciones ----------

def portada(d):
    p = d["persona"]
    lugar = f'{p["ciudad"]}, {p["provincia"]}'
    estado = f'<p class="estado">{e(p["disponibilidad"])}</p>' if p.get("disponible") else ""
    cv = f'<a class="boton secundario" href="{e(p["cv"])}">Descargar CV</a>' if p.get("cv") else ""
    return f"""<section class="portada" aria-labelledby="titulo">
  <div class="envoltura">
    <div class="presentacion">
      <h1 id="titulo">{e(p["nombre"])}</h1>
      <p class="rol">{e(p["rol"])} en {e(lugar)}</p>
      <p class="bajada">{e(p["bajada"])}</p>
      <div class="acciones">
        <a class="boton" href="#proyectos">Ver proyectos</a>
        <a class="boton secundario" href="#contacto">Escribime</a>
        {cv}
      </div>
      {estado}
    </div>
    <figure class="pantalla">
      <div class="hud" aria-hidden="true"><span>1UP <b>{e(p["nombre_de_pila"].upper())}</b></span><span>NIVEL <b>JUNIOR</b></span></div>
      <img src="img/escena-768.webp" srcset="img/escena-768.webp 768w, img/escena-1280.webp 1280w" sizes="(max-width: 900px) calc(100vw - 72px), 620px" width="768" height="576" fetchpriority="high" alt="Ilustración en pixel art: un personaje con mochila camina por un camino de tierra colorada entre la selva misionera y las araucarias, hacia el sol del atardecer. Más adelante flota un mate.">
    </figure>
  </div>
</section>"""


def sobre(d):
    p = d["persona"]
    parrafos = "".join(f"<p>{e(t)}</p>" for t in p["sobre_mi"])
    ficha = "".join(f'<div><dt>{e(f["dato"])}</dt><dd>{e(f["valor"])}</dd></div>' for f in p["ficha"])
    grupos = "".join(
        f'<div class="grupo"><h4>{e(g["grupo"])}</h4>{lista(g["items"], "")}</div>' for g in d["habilidades"])
    return f"""<section id="sobre-mi" class="banda sobre" aria-labelledby="t-sobre">
  <div class="envoltura">
    <div class="cabecera"><h2 id="t-sobre">Sobre mí</h2></div>
    <div class="grilla">
      <div class="texto">{parrafos}</div>
      <aside class="ficha" aria-labelledby="t-ficha">
        <h3 id="t-ficha">{icono("mate")}Ficha</h3>
        <dl>{ficha}</dl>
      </aside>
    </div>
    <div class="inventario">
      <h3>Con qué trabajo</h3>
      <div class="grupos">{grupos}</div>
    </div>
  </div>
</section>"""


def visual_proyecto(pr):
    capturas = pr.get("capturas") or []
    if capturas:
        grande = capturas[0]
        html = (f'<img class="grande" src="{e(grande["src"])}" width="{grande["ancho"]}" height="{grande["alto"]}" '
                f'loading="lazy" decoding="async" alt="{e(grande["alt"])}">')
        if len(capturas) > 1:
            celu = capturas[1]
            html += (f'<img class="celu" src="{e(celu["src"])}" width="{celu["ancho"]}" height="{celu["alto"]}" '
                     f'loading="lazy" decoding="async" alt="{e(celu["alt"])}">')
        return f'<div class="visual capturas">{html}</div>'
    tono = f' data-tono="{e(pr["tono"])}"' if pr.get("tono") else ""
    return f'<div class="visual tapa"{tono}>{icono(pr["icono"])}</div>'


def proyecto(pr):
    pid = e(pr["id"])
    insignias = f'<span class="insignia {clase_insignia(pr["estado"])}">{e(pr["estado"])}</span>'
    if pr.get("privado"):
        insignias += '<span class="insignia privado">Repositorio privado</span>'
    puntos = lista(pr.get("puntos", []), "puntos") if pr.get("puntos") else ""
    nota = f'<p class="nota">{e(pr["nota_privado"])} <a href="#contacto">Ir a contacto</a>.</p>' if pr.get("nota_privado") else ""
    return f"""<article class="proyecto" id="{pid}" aria-labelledby="p-{pid}">
    {visual_proyecto(pr)}
    <div class="info">
      <p class="meta"><span>{e(pr["tipo"])}</span>{insignias}</p>
      <h3 id="p-{pid}">{e(pr["titulo"])}</h3>
      <dl class="par">
        <div><dt>El problema</dt><dd>{e(pr["problema"])}</dd></div>
        <div><dt>Cómo lo resolví</dt><dd>{e(pr["solucion"])}</dd></div>
      </dl>
      {puntos}
      {lista(pr["stack"], "stack", "Tecnologías")}
      {enlaces(pr.get("links"), pr["titulo"])}{nota}
    </div>
  </article>"""


def tarjeta_web(w):
    return f"""<article class="tarjeta">
        {icono(w["icono"])}
        <p class="meta"><span>{e(w["tipo"])}</span></p>
        <h4>{e(w["titulo"])}</h4>
        <p><b>El problema:</b> {e(w["problema"])}</p>
        <p><b>Cómo lo resolví:</b> {e(w["solucion"])}</p>
        {lista(w["stack"], "stack", "Tecnologías")}
      </article>"""


def tarjeta_practica(x, url_sitio):
    demo = x["demo"] if x["demo"].startswith("http") else url_sitio + x["demo"]
    links = [{"texto": "Probarlo", "url": demo}, {"texto": "Ver el código", "url": x["codigo"]}]
    return f"""<article class="tarjeta practica">
        {icono(x["icono"])}
        <h4>{e(x["titulo"])}</h4>
        <p>{e(x["descripcion"])}</p>
        {lista(x["stack"], "stack", "Tecnologías")}
        {enlaces(links, x["titulo"])}
      </article>"""


def proyectos(d):
    articulos = "\n  ".join(proyecto(pr) for pr in d["proyectos"])
    webs = d.get("webs")
    bloque_webs = ""
    if webs and webs.get("items"):
        tarjetas = "\n      ".join(tarjeta_web(w) for w in webs["items"])
        bloque_webs = f"""<div class="webs">
    <h3>{e(webs["titulo"])}</h3>
    <p>{e(webs["intro"])}</p>
    <div class="tarjetas">
      {tarjetas}
    </div>
  </div>"""
    practicas = d.get("practicas")
    bloque_practicas = ""
    if practicas and practicas.get("items"):
        tarjetas = "\n      ".join(tarjeta_practica(x, d["sitio"]["url"]) for x in practicas["items"])
        bloque_practicas = f"""<div class="webs practicas">
    <h3>{e(practicas["titulo"])}</h3>
    <p>{e(practicas["intro"])}</p>
    <div class="tarjetas">
      {tarjetas}
    </div>
  </div>"""
    bloque_proximos = ""
    if d.get("proximos"):
        items = "".join(f'<li><b>{e(x["titulo"])}</b>{e(x["detalle"])}</li>' for x in d["proximos"])
        bloque_proximos = f"""<div class="proximos">
    {icono("cartucho")}
    <div><h3>Lo próximo</h3><ul>{items}</ul></div>
  </div>"""
    return f"""<section id="proyectos" class="banda" aria-labelledby="t-proyectos">
  <div class="envoltura">
  <div class="cabecera"><h2 id="t-proyectos">Proyectos</h2><p>Cada uno resuelve un problema concreto.</p></div>
  {articulos}
  {bloque_webs}
  {bloque_practicas}
  {bloque_proximos}
  </div>
</section>"""


def colaboracion(c):
    cid = e(c["id"])
    miembros = []
    for m in c["equipo"]:
        yo = m.get("yo")
        nombre = f'{m["codigo"]} (yo)' if yo else m["codigo"]
        miembros.append(f'<li class="miembro{" yo" if yo else ""}">{icono("jugador", m["color"])}'
                        f'<b>{e(nombre)}</b><span>{e(m["area"])}</span></li>')
    return f"""<article class="colab" aria-labelledby="c-{cid}">
      <div class="equipo-caja">
        <ol class="equipo" aria-label="Equipo y módulo de cada integrante">{"".join(miembros)}</ol>
        <p class="equipo-nota">Cada integrante era dueño de un módulo, sus archivos y sus rutas.</p>
      </div>
      <div class="info">
        <p class="meta"><span>{e(c["tipo"])}</span><span class="insignia nota">{e(c["fecha"])}</span></p>
        <h3 id="c-{cid}">{e(c["titulo"])}</h3>
        <p class="contexto">{e(c["contexto"])}</p>
        <dl class="par">
          <div><dt>Qué es</dt><dd>{e(c["que_es"])}</dd></div>
          <div><dt>Mi parte</dt><dd>{e(c["mi_parte"])}</dd></div>
          <div><dt>Cómo trabajamos</dt><dd>{e(c["como"])}</dd></div>
        </dl>
        {lista(c["stack"], "stack", "Tecnologías")}
        {enlaces(c.get("links"), c["titulo"])}
      </div>
    </article>"""


def colaboraciones(d):
    if not d.get("colaboraciones"):
        return ""
    articulos = "\n    ".join(colaboracion(c) for c in d["colaboraciones"])
    return f"""<section id="colaboraciones" class="banda colaboraciones" aria-labelledby="t-colab">
  <div class="envoltura">
    <div class="cabecera"><h2 id="t-colab">Colaboraciones</h2><p>Proyectos en equipo, con pull requests, revisiones y un dueño para cada parte.</p></div>
    {articulos}
  </div>
</section>"""


def cursos(d):
    items = []
    for c in d["formacion"]:
        clase = "curso" if "curso" in c["estado"].lower() else "nota"
        items.append(f"""<li class="logro">
        {icono("trofeo")}
        <div>
          <h3>{e(c["titulo"])}</h3>
          <p class="donde">{e(c["lugar"])}</p>
          <p class="detalle">{e(c["detalle"])}</p>
        </div>
        <p class="cuando"><span class="anio">{e(c["fecha"])}</span><span class="insignia {clase}">{e(c["estado"])}</span></p>
      </li>""")
    return f"""<section id="cursos" class="banda" aria-labelledby="t-cursos">
  <div class="envoltura">
    <div class="cabecera"><h2 id="t-cursos">Cursos y formación</h2></div>
    <ol class="logros">
      {"".join(items)}
    </ol>
  </div>
</section>"""


def contacto(d):
    p, c = d["persona"], d["contacto"]
    mail = e(p["email"])
    return f"""<section id="contacto" class="banda contacto" aria-labelledby="t-contacto">
  <div class="envoltura">
    <h2 id="t-contacto">Contacto</h2>
    <p class="intro">{e(c["texto"])}</p>
    <div class="mail"><span id="mail">{mail}</span><button type="button" class="boton" id="copiar" data-copiar="{mail}">Copiar mail</button></div>
    <ul class="redes">
      <li><a class="boton" href="mailto:{mail}">Escribir un mail</a></li>
      <li><a class="boton" href="{e(p["linkedin"])}">Perfil de LinkedIn</a></li>
      <li><a class="boton" href="{e(p["github"])}">Perfil de GitHub</a></li>
    </ul>
    <p class="zona">{e(c["zona_horaria"])}</p>
  </div>
</section>"""


# ---------- Datos para buscadores ----------

def jsonld(d):
    s, p = d["sitio"], d["persona"]
    stack = []
    for g in d["habilidades"][:3]:
        stack += [i for i in g["items"] if i not in stack]
    persona = {
        "@type": "Person",
        "@id": s["url"] + "#persona",
        "name": p["nombre"],
        "givenName": p["nombre_de_pila"],
        "familyName": p["apellido"],
        "jobTitle": p["rol"],
        "url": s["url"],
        "email": "mailto:" + p["email"],
        "address": {"@type": "PostalAddress", "addressLocality": p["ciudad"],
                    "addressRegion": p["provincia"], "addressCountry": p["codigo_pais"]},
        "sameAs": [p["github"], p["linkedin"]],
        "knowsAbout": stack,
        "alumniOf": [{"@type": "EducationalOrganization", "name": n}
                     for n in dict.fromkeys(c["lugar"] for c in d["formacion"])],
    }
    datos = {
        "@context": "https://schema.org",
        "@type": "ProfilePage",
        "name": s["titulo"],
        "url": s["url"],
        "inLanguage": s["idioma"],
        "dateModified": s["actualizado"],
        "mainEntity": persona,
    }
    texto = json.dumps(datos, ensure_ascii=False, indent=2)
    return texto.replace("</", "<\\/")


def fecha_larga(iso):
    f = date.fromisoformat(iso)
    return f"{f.day} de {MESES[f.month - 1]} de {f.year}"


def manifest(d):
    s, p = d["sitio"], d["persona"]
    return json.dumps({
        "name": s["titulo"],
        "short_name": p["nombre"],
        "description": s["descripcion"],
        "lang": s["idioma"],
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": "#0F241D",
        "theme_color": "#0F241D",
        "icons": [
            {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }, ensure_ascii=False, indent=2) + "\n"


def pagina_404(d, css):
    s = d["sitio"]
    css_raiz = css.replace('url("fonts/', 'url("/fonts/')
    return f"""<!DOCTYPE html>
<html lang="{e(s["idioma"])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Página no encontrada</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0F241D">
<link rel="icon" href="/icons/favicon.svg" type="image/svg+xml">
<style>
{css_raiz}
.fin {{ min-height: 100vh; display: grid; place-items: center; text-align: center; padding: 32px var(--margen); }}
.fin h1 {{ font-size: clamp(2.6rem, 9vw, 5rem); color: var(--sol); }}
.fin p {{ margin: 18px auto 30px; max-width: 30em; font-size: 1.15rem; color: var(--salvia); }}
.fin svg {{ width: 96px; height: 96px; margin: 0 auto 24px; }}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{simbolos()}</svg>
<main class="fin">
  <div>
    {icono("mate")}
    <h1>Game over</h1>
    <p>Esta página no existe o cambió de lugar. Volvé al inicio para seguir jugando.</p>
    <a class="boton" href="/">Volver al inicio</a>
  </div>
</main>
</body>
</html>
"""


def pagina_legales(d, css):
    """Privacidad, cookies y términos, a partir de legales.html."""
    s, p = d["sitio"], d["persona"]
    cuerpo = (RAIZ / "legales.html").read_text(encoding="utf-8")
    for clave, valor in {
        "version": s["legales_version"], "version_texto": fecha_larga(s["legales_version"]),
        "nombre": p["nombre"], "ciudad": p["ciudad"], "provincia": p["provincia"], "email": p["email"],
    }.items():
        cuerpo = cuerpo.replace("{{" + clave + "}}", e(valor))
    if "{{" in cuerpo:
        raise ValueError("Quedó un marcador sin reemplazar en legales.html")
    return f"""<!DOCTYPE html>
<html lang="{e(s["idioma"])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Privacidad, cookies y términos | {e(p["nombre"])}</title>
<meta name="description" content="Política de privacidad, política de cookies y términos de uso del portafolio de {e(p["nombre"])}.">
<link rel="canonical" href="{e(s["url"])}legales.html">
<meta name="theme-color" content="#0F241D">
<link rel="icon" href="icons/favicon.svg" type="image/svg+xml">
<style>
{css}
</style>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{simbolos()}</svg>
<header class="barra"><div class="envoltura">
  <a class="logo" href="index.html">{icono("mate")}{e(p["nombre"])}</a>
  <nav class="menu" aria-label="Principal"><ul><li><a href="index.html">Volver al portafolio</a></li></ul></nav>
</div></header>
<main id="contenido">
{cuerpo}</main>
<footer class="pie"><div class="envoltura">
  <p>© {e(s["actualizado"][:4])} {e(p["nombre"])}</p>
  <p><a href="index.html">Volver al portafolio</a></p>
</div></footer>
</body>
</html>
"""


def armar():
    validar()
    d = json.loads((RAIZ / "contenido.json").read_text(encoding="utf-8"))
    css = (RAIZ / "estilos.css").read_text(encoding="utf-8").strip()
    js = (RAIZ / "app.js").read_text(encoding="utf-8").strip()
    s, p = d["sitio"], d["persona"]

    codigo = s.get("codigo_del_sitio")
    reemplazos = {
        "idioma": e(s["idioma"]),
        "titulo": e(s["titulo"]),
        "descripcion": e(s["descripcion"]),
        "url": e(s["url"]),
        "nombre": e(p["nombre"]),
        "nombre_de_pila": e(p["nombre_de_pila"]),
        "apellido": e(p["apellido"]),
        "rol_minuscula": e(p["rol"][0].lower() + p["rol"][1:]),
        "anio": e(s["actualizado"][:4]),
        "actualizado": e(s["actualizado"]),
        "actualizado_texto": e(fecha_larga(s["actualizado"])),
        "codigo_del_sitio": f'<p><a href="{e(codigo)}">Código del sitio</a></p>' if codigo else "",
        "legales_version": e(s["legales_version"]),
        "css": css,
        "js": js,
        "jsonld": jsonld(d),
        "simbolos": simbolos(),
        "portada": portada(d),
        "sobre": sobre(d),
        "proyectos": proyectos(d),
        "colaboraciones": colaboraciones(d),
        "cursos": cursos(d),
        "contacto": contacto(d),
    }
    html = (RAIZ / "plantilla.html").read_text(encoding="utf-8")
    for clave, valor in reemplazos.items():
        html = html.replace("{{" + clave + "}}", valor)
    if "{{" in html:
        raise ValueError("Quedó un marcador sin reemplazar en plantilla.html")

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for carpeta in ("fonts", "img", "icons"):
        shutil.copytree(RAIZ / "assets" / carpeta, DIST / carpeta)
    for archivo in (RAIZ / "assets").iterdir():  # sueltos, como un cv.pdf
        if archivo.is_file() and not archivo.name.startswith("."):
            shutil.copy(archivo, DIST / archivo.name)
    (DIST / "index.html").write_text(html, encoding="utf-8")
    (DIST / "legales.html").write_text(pagina_legales(d, css), encoding="utf-8")
    (DIST / "404.html").write_text(pagina_404(d, css), encoding="utf-8")
    (DIST / "manifest.json").write_text(manifest(d), encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {s['url']}sitemap.xml\n", encoding="utf-8")
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'  <url><loc>{e(s["url"])}</loc><lastmod>{e(s["actualizado"])}</lastmod></url>\n'
        f'  <url><loc>{e(s["url"])}legales.html</loc><lastmod>{e(s["legales_version"])}</lastmod></url>\n'
        '</urlset>\n', encoding="utf-8")
    if (RAIZ / "CNAME").exists():  # dominio propio, si lo hay
        shutil.copy(RAIZ / "CNAME", DIST / "CNAME")
    peso = sum(f.stat().st_size for f in DIST.rglob("*") if f.is_file())
    print(f"Listo: dist/ ({peso / 1024:.0f} KB en total, index.html {len(html.encode()) / 1024:.0f} KB)")


if __name__ == "__main__":
    armar()
