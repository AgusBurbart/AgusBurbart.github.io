"""Genera las imágenes en pixel art del portafolio.

    python herramientas/pixelart.py

Escribe en assets/: la escena de la portada (img/escena-*.webp), los íconos
del sitio (icons/) y una hoja de contacto de sprites para revisar a ojo
(herramientas/_hoja.png, no se publica).
"""
import math
import random
from pathlib import Path

from PIL import Image

from sprites import PALETA, SPRITES, validar

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"

W, H = 256, 192          # resolución "de consola" de la escena
GY = 118                 # donde empieza el suelo
SOL_X, SOL_Y, SOL_R = 150, 108, 17

CIELO = ["#10263A", "#16314A", "#22405A", "#3B4D64", "#665268",
         "#94605E", "#C4704F", "#E5935A", "#F4BE6C", "#FAD98F"]
LEJOS, MEDIO, CERCA, MONTE = "#55606A", "#344C4F", "#20393A", "#15302A"
PASTO, PASTO_2, PASTO_3 = "#163428", "#1F4634", "#2B5C40"
CAMINO_CERCA, CAMINO_LEJOS = "#A8452B", "#D9693F"
CAMINO_LUZ, CAMINO_SURCO, BANQUINA = "#EE8B55", "#86331F", "#5E2617"
HOJAS = "#0C2019"

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def umbral(x, y):
    return (BAYER[y % 4][x % 4] + 0.5) / 16


def mezcla(a, b, f):
    a, b = rgb(a), rgb(b)
    return "#%02X%02X%02X" % tuple(round(a[i] + (b[i] - a[i]) * f) for i in range(3))


class Lienzo:
    def __init__(self, w, h):
        self.img = Image.new("RGB", (w, h))
        self.px = self.img.load()
        self.w, self.h = w, h

    def pon(self, x, y, color):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = rgb(color)

    def linea_h(self, x0, x1, y, color):
        for x in range(int(round(x0)), int(round(x1)) + 1):
            self.pon(x, y, color)

    def sprite(self, nombre_o_filas, x0, y0, extra=None):
        filas = SPRITES[nombre_o_filas] if isinstance(nombre_o_filas, str) else nombre_o_filas
        paleta = dict(PALETA, **(extra or {}))
        for y, fila in enumerate(filas):
            for x, letra in enumerate(fila):
                if letra != ".":
                    self.pon(x0 + x, y0 + y, paleta[letra])


def cresta(x, base, partes):
    return base + sum(a * math.sin(x * f + fase) for a, f, fase in partes)


def araucaria(lz, x0, base, alto, color):
    """Araucaria misionera: tronco recto y copa en candelabro, con mechones en las puntas."""
    tope = base - alto
    for y in range(tope + 1, base + 1):
        lz.pon(x0, y, color)
    for nivel, ancho in enumerate((7, 5, 3)):
        y = tope + nivel * 3
        for dx in range(1, ancho + 1):
            yy = y + 1 if dx < ancho - 1 else y
            lz.pon(x0 - dx, yy, color)
            lz.pon(x0 + dx, yy, color)
        for sx in (-ancho, ancho):
            lz.linea_h(x0 + sx - 1, x0 + sx + 1, y - 1, color)
            lz.linea_h(x0 + sx - 1, x0 + sx + 1, y, color)
    lz.linea_h(x0 - 1, x0 + 1, tope - 1, color)
    lz.linea_h(x0 - 2, x0 + 2, tope, color)


def copa(lz, cx, cy, r, color, borde=None):
    """Copa de árbol redondeada; el borde que mira al sol queda iluminado."""
    lado = 1 if cx < SOL_X else -1
    dentro = lambda x, y: x * x + y * y * 1.3 <= r * r
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            if dentro(x, y):
                c = color
                if borde and y < r // 2 and not dentro(x + lado, y - 1):
                    c = borde
                lz.pon(cx + x, cy + y, c)


def helecho(lz, x0, y0, largo, direccion, color):
    """Hoja de helecho del primer plano, curvada hacia arriba."""
    for i in range(largo):
        t = i / largo
        x = x0 + direccion * i
        y = y0 - math.sin(t * math.pi * 0.9) * largo * 0.55
        lz.pon(x, y, color)
        lz.pon(x, y + 1, color)
        if i % 3 == 0 and i > 2:
            hoja = int(6 * (1 - t)) + 2
            for k in range(hoja):
                lz.pon(x - direccion * k * 0.4, y - k, color)
                lz.pon(x + direccion * k * 0.2, y + k * 0.8, color)


def escena():
    random.seed(7)
    lz = Lienzo(W, H)
    n = len(CIELO)

    # Cielo del atardecer con tramado ordenado.
    for y in range(GY):
        t = min(1.0, y / (GY - 10))
        pos = (t ** 1.3) * (n - 1)
        i = int(pos)
        f = pos - i
        for x in range(W):
            lz.pon(x, y, CIELO[min(i + 1, n - 1)] if f > umbral(x, y) else CIELO[i])

    # Estrellas en la parte alta.
    for _ in range(26):
        x, y = random.randrange(W), random.randrange(4, 44)
        if abs(x - SOL_X) > 30:
            lz.pon(x, y, "#9FB3BE" if random.random() < 0.7 else "#F4EADB")

    # Nubes finas iluminadas desde abajo.
    for (x0, x1, y) in [(18, 92, 62), (34, 70, 59), (176, 244, 74), (196, 228, 71), (100, 132, 84)]:
        lz.linea_h(x0 + 2, x1 - 2, y - 1, "#7A5866")
        lz.linea_h(x0, x1, y, "#C9785C")
        lz.linea_h(x0 + 4, x1 - 6, y + 1, "#EFA46A")

    # Resplandor y disco del sol.
    for y in range(SOL_Y - SOL_R - 14, SOL_Y + 2):
        for x in range(SOL_X - SOL_R - 14, SOL_X + SOL_R + 15):
            d = math.hypot(x - SOL_X, y - SOL_Y)
            if d < SOL_R - 3:
                lz.pon(x, y, "#FFF4D2")
            elif d < SOL_R:
                lz.pon(x, y, "#FDE29A")
            elif d < SOL_R + 13 and umbral(x, y) < (1 - (d - SOL_R) / 13) * 0.75:
                lz.pon(x, y, CIELO[-1] if d < SOL_R + 7 else CIELO[-2])

    # Cerros lejanos, medios y la selva.
    lejos = [cresta(x, GY - 12, [(4, 0.045, 0.5), (3, 0.11, 2.1), (1.5, 0.23, 0.3)]) for x in range(W)]
    medio = [cresta(x, GY - 3, [(6, 0.03, 2.4), (2.5, 0.09, 0.7), (1, 0.31, 1.3)]) for x in range(W)]
    for x in range(W):
        for y in range(int(lejos[x]), GY + 4):
            lz.pon(x, y, LEJOS)
    for x in range(W):
        for y in range(int(medio[x]), GY + 6):
            lz.pon(x, y, MEDIO)
    for x0, alto in ((24, 17), (66, 14), (208, 16), (240, 19)):
        araucaria(lz, x0, int(medio[x0]) + 1, alto, CERCA)
    for x0, alto in ((104, 10), (190, 11)):
        araucaria(lz, x0, int(lejos[x0]) + 1, alto, MEDIO)

    # Suelo.
    for y in range(GY, H):
        for x in range(W):
            lz.pon(x, y, PASTO)
    for _ in range(420):
        x, y = random.randrange(W), random.randrange(GY + 2, H)
        c = PASTO_2 if random.random() < 0.75 else PASTO_3
        lz.pon(x, y, c)
        if y > 150:
            lz.pon(x, y - 1, c)

    # Camino de tierra colorada con curva en S.
    vx, abajo = SOL_X, 116
    for y in range(GY, H):
        t = (y - GY) / (H - 1 - GY)
        centro = vx + (abajo - vx) * t + 26 * math.sin(t * math.pi * 1.5) * (1 - t) * t * 3.2
        mitad = 0.6 + 64 * t ** 1.25
        base = mezcla(CAMINO_LEJOS, CAMINO_CERCA, min(1, t * 1.25))
        for x in range(int(centro - mitad) - 1, int(centro + mitad) + 2):
            dx = (x - centro) / max(mitad, 0.5)
            if abs(dx) > 1.0:
                if abs(dx) < 1.0 + 1.6 / max(mitad, 1):
                    lz.pon(x, y, BANQUINA)
                continue
            c = base
            if 0.30 < abs(dx) < 0.42 and umbral(x, y) < 0.6:
                c = CAMINO_SURCO
            elif dx > 0.82:
                c = CAMINO_LUZ if t < 0.7 else mezcla(CAMINO_LUZ, base, 0.5)
            elif random.random() < 0.05:
                c = CAMINO_LUZ
            lz.pon(x, y, c)

    # La selva a los costados, con copas redondas.
    for cx, cy, r in [(8, 122, 12), (26, 118, 10), (44, 124, 11), (62, 121, 8), (78, 127, 9),
                      (14, 138, 12), (36, 140, 11), (92, 131, 7),
                      (214, 122, 10), (232, 117, 12), (250, 124, 11), (198, 128, 8),
                      (242, 140, 12), (222, 138, 10), (186, 133, 6)]:
        copa(lz, cx, cy, r, CERCA, borde="#46644F")
        for y in range(cy + r // 2, min(H, cy + r + 18)):
            for x in range(cx - r + 2, cx + r - 1):
                if lz.px[x % W, y] in (rgb(PASTO), rgb(PASTO_2), rgb(PASTO_3)):
                    lz.pon(x, y, MONTE)

    # Luciérnagas sobre la selva.
    for _ in range(16):
        x = random.choice([random.randrange(4, 96), random.randrange(180, 252)])
        y = random.randrange(112, 150)
        lz.pon(x, y, "#F6E27A")

    # El jugador camina hacia el sol; un mate flota más adelante.
    lz.sprite(JUGADOR_ESPALDA, 112, 160)
    lz.sprite(MATE_CHICO, 149, 126)
    for dx, dy in [(-3, 2), (9, 0), (3, -3), (-2, -2), (10, 5)]:
        lz.pon(149 + dx, 126 + dy, "#F6C453")

    # Helechos del primer plano.
    for x0, y0, largo, d in [(0, 191, 34, 1), (4, 186, 26, 1), (255, 191, 36, -1), (251, 184, 24, -1)]:
        helecho(lz, x0, y0, largo, d, HOJAS)
    return lz.img


JUGADOR_ESPALDA = [
    "....hhhh....",
    "...hhhhhh...",
    "..hhhhhhhh..",
    "..hhhhhhhh..",
    "..hhhhhhhh..",
    "...hhhhhh...",
    "....pppp....",
    "..bbssssbb..",
    ".bbssssssbb.",
    ".bbsSSSSsbb.",
    ".pbssssssbp.",
    ".p.ssssss.p.",
    "...nnnnnn...",
    "...nnn.nnn..",
    "...nn...nn..",
    "...kk...kk..",
]

MATE_CHICO = [
    ".....k.",
    "....kw.",
    ".kkkWk.",
    "kcccWck",
    "kttttTk",
    "kttttTk",
    ".kttTk.",
    "..kkk..",
]


def escalar(img, factor):
    return img.resize((img.width * factor, img.height * factor), Image.NEAREST)


def sprite_img(nombre, extra=None):
    filas = SPRITES[nombre]
    img = Image.new("RGBA", (len(filas[0]), len(filas)), (0, 0, 0, 0))
    paleta = dict(PALETA, **(extra or {}))
    for y, fila in enumerate(filas):
        for x, letra in enumerate(fila):
            if letra != ".":
                img.putpixel((x, y), rgb(paleta[letra]) + (255,))
    return img


def icono(lado, margen, fondo="#0F241D"):
    """Mate centrado sobre el verde monte, con escala entera."""
    base = sprite_img("mate")
    factor = max(1, (lado - 2 * margen) // base.width)
    grande = escalar(base, factor)
    lienzo = Image.new("RGBA", (lado, lado), rgb(fondo) + (255,))
    off = (lado - grande.width) // 2
    lienzo.alpha_composite(grande, (off, off))
    return lienzo.convert("RGB")


def favicon_svg():
    from sprites import a_svg_paths
    w, h, paths = a_svg_paths("mate")
    cuerpo = "".join(f'<path fill="{c}" d="{d}"/>' for c, d in paths)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {w + 2} {h + 2}" '
            f'shape-rendering="crispEdges"><rect x="-1" y="-1" width="{w + 2}" height="{h + 2}" '
            f'rx="2" fill="#0F241D"/>{cuerpo}</svg>\n')


def hoja_de_contacto():
    nombres = list(SPRITES)
    hoja = Image.new("RGBA", (len(nombres) * 20 * 6, 20 * 6), (15, 36, 29, 255))
    for i, n in enumerate(nombres):
        extra = {"x": "#5CC8C1"} if n == "jugador" else None
        hoja.alpha_composite(escalar(sprite_img(n, extra), 6), (i * 120 + 12, 12))
    return hoja


def main():
    validar()
    (ASSETS / "img").mkdir(parents=True, exist_ok=True)
    (ASSETS / "icons").mkdir(parents=True, exist_ok=True)
    img = escena()
    for factor in (3, 5):
        escalar(img, factor).save(ASSETS / "img" / f"escena-{W * factor}.webp", lossless=True, quality=100, method=6)
    escalar(img, 4).save(RAIZ / "herramientas" / "_escena.png")
    (ASSETS / "icons" / "favicon.svg").write_text(favicon_svg(), encoding="utf-8")
    icono(180, 18).save(ASSETS / "icons" / "apple-touch-icon.png")
    icono(192, 16).save(ASSETS / "icons" / "icon-192.png")
    icono(512, 40).save(ASSETS / "icons" / "icon-512.png")
    icono(512, 104).save(ASSETS / "icons" / "icon-maskable-512.png")
    icono(48, 0).resize((32, 32), Image.NEAREST).save(ASSETS / "icons" / "favicon-32.png")
    hoja_de_contacto().save(RAIZ / "herramientas" / "_hoja.png")
    print("listo")


if __name__ == "__main__":
    main()
