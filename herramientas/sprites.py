"""Sprites en pixel art del portafolio.

Cada sprite es una lista de filas; cada letra es un color de PALETA y el punto
es transparente. La "x" del sprite "jugador" se reemplaza por el color de la
remera. build.py los convierte en SVG y pixelart.py en PNG.
"""

PALETA = {
    "k": "#0A1A14",  # contorno
    "c": "#F4EADB",  # crema
    "s": "#F6C453",  # sol
    "S": "#C9932E",  # sol oscuro
    "t": "#E06A45",  # tierra colorada
    "T": "#A8432A",  # tierra oscura
    "g": "#8DBF4A",  # yerba
    "G": "#4E7F2E",  # yerba oscura
    "w": "#E3E8E6",  # metal claro
    "W": "#9AA9A8",  # metal
    "b": "#5CC8C1",  # río
    "B": "#2E7C86",  # río oscuro
    "h": "#3B2A20",  # pelo
    "p": "#E8B48A",  # piel
    "n": "#27415A",  # pantalón
    "r": "#D94A3A",  # baliza
}

SPRITES = {
    # El mate en tierra colorada: logo y favicon.
    "mate": [
        "............kk..",
        "...........kwk..",
        "..........kwk...",
        ".........kWk....",
        "....kkkkkWkk....",
        "...kgggggWgGk...",
        "..kcccccccccck..",
        "..kWWWWWWWWWWk..",
        ".kttttttttttTTk.",
        "kttcttttttttTTTk",
        "kttcttttttttTTTk",
        "kttttttttttTTTTk",
        ".kttttttttTTTTk.",
        ".kTtttttttTTTTk.",
        "..kkTTTTTTTTkk..",
        "....kkkkkkkk....",
    ],
    # Turnos online: calendario con un turno marcado.
    "calendario": [
        "................",
        "...kk......kk...",
        ".kkwkkkkkkkkwkk.",
        ".kttttttttttttk.",
        ".kttttttttttttk.",
        ".kcccccccccccck.",
        ".kcWcWcWcWcWcck.",
        ".kcccccccccccck.",
        ".kcWcWsssscWcck.",
        ".kccccsSSscccck.",
        ".kcWcWsssscWcck.",
        ".kcccccccccccck.",
        ".kcWcWcWcWcWcck.",
        ".kcccccccccccck.",
        ".kkkkkkkkkkkkkk.",
        "................",
    ],
    # API de la Biblioteca: libro abierto.
    "libro": [
        "................",
        "................",
        "..kkkk....kkkk..",
        ".kcccckkkkcccck.",
        "kcWWWWcckcWWWWck",
        "kccccccckcccccck",
        "kcWWWWcckcWWWWck",
        "kccccccckcccccck",
        "kcWWWWcckcWWWWck",
        "kccccccckcccccck",
        "kcWWWccckccWWWck",
        "kccccccckcccccck",
        "kbbbbbbkkkbbbbbk",
        ".kkkkkkk.kkkkkk.",
        "................",
        "................",
    ],
    # Sistema del lubricentro: llave y gota de aceite.
    "llave": [
        "................",
        ".........kkk....",
        "........kwwwk...",
        ".......kwk.kk...",
        ".......kwk......",
        "......kwwk..kk..",
        ".....kwwWkkkwk..",
        "....kwwWWwwwk...",
        "...kwwWkkkkk....",
        "..kwwWk.........",
        ".kwwWk.....kk...",
        "kwwWk.....kssk..",
        "kwWk.....kssSSk.",
        ".kk......kssSSk.",
        "..........kSSk..",
        "...........kk...",
    ],
    # Web del abogado: balanza.
    "balanza": [
        "................",
        ".......kk.......",
        "......kssk......",
        ".kkkkkkSSkkkkkk.",
        ".kssssssssssssk.",
        "..k....ss....k..",
        ".k.k...ss...k.k.",
        "k...k..ss..k...k",
        "kSSSSk.ss.kSSSSk",
        ".kSSk..ss..kSSk.",
        "..kk...ss...kk..",
        ".......ss.......",
        ".......ss.......",
        ".....kSSSSk.....",
        "....kssssssk....",
        "....kkkkkkkk....",
    ],
    # Web de la peluquería: tijera.
    "tijera": [
        "................",
        ".kk..........kk.",
        "kwwk........kwwk",
        "kwWwk......kwWwk",
        ".kwWwk....kwWwk.",
        "..kwWwk..kwWwk..",
        "...kwWwkkwWwk...",
        "....kwWwwWwk....",
        ".....kwssWk.....",
        "....ktkkkktk....",
        "...kttk..kttk...",
        "..ktTtk..ktTtk..",
        "..kt.tk..kt.tk..",
        "..ktttk..ktttk..",
        "...kkk....kkk...",
        "................",
    ],
    # Prototipo del lubricentro: grúa de auxilio.
    "grua": [
        "................",
        "................",
        "................",
        "...........r....",
        "..........kkk...",
        ".........kbbsk..",
        ".........kbbssk.",
        "kkkkkkkkkksssssk",
        "kWWWWWWWWksssssk",
        "kkkkkkkkkksssssk",
        ".kSSSSSSSSSSSSSk",
        ".kkkkkkkkkkkkkkk",
        "..kkk.....kkk...",
        ".kkWkk...kkWkk..",
        "..kkk.....kkk...",
        "................",
    ],
    # Tonelclic: tonel de bebidas.
    "tonel": [
        "................",
        "....kkkkkkkk....",
        "...kTTTTTTTTk...",
        "..kWWWWWWWWWWk..",
        "..kttttttttTTk..",
        ".kttcttttttTTTk.",
        ".kttcttttttTTTk.",
        ".kWWWWWWWWWWWWk.",
        ".kttcttttttTTTk.",
        ".kttcttttttTTTk.",
        ".kttttttttTTTTk.",
        "..kWWWWWWWWWWk..",
        "..kttttttttTTk..",
        "...kTTTTTTTTk...",
        "....kkkkkkkk....",
        "................",
    ],
    # Cursos: trofeo.
    "trofeo": [
        "................",
        "...kkkkkkkkkk...",
        ".kkssssssssSSkk.",
        "ks.kssssssSSk.Sk",
        "ks.kscsssSSSk.Sk",
        ".ks.kcssSSSk.Sk.",
        "..kk.ksSSSk.kk..",
        ".....kssSSk.....",
        "......ksSk......",
        "......ksSk......",
        ".....kssSSk.....",
        "....kkkkkkkk....",
        "....kTTTTTTk....",
        "....kTccccTk....",
        "....kkkkkkkk....",
        "................",
    ],
    # Lo que viene: cartucho.
    "cartucho": [
        "................",
        "................",
        "..kkkkkkkkkkkk..",
        "..kWWWWWWWWWWk..",
        "..kWkkkkkkkkWk..",
        "..kWkttttttkWk..",
        "..kWktssttTkWk..",
        "..kWkttsstTkWk..",
        "..kWkttttTTkWk..",
        "..kWkkkkkkkkWk..",
        "..kWWWWWWWWWWk..",
        "..kWWWWWWWWWWk..",
        "..kWkWkWkWkWWk..",
        "..kkkkkkkkkkkk..",
        "................",
        "................",
    ],
    # Práctica: generador de contraseñas.
    "candado": [
        "................",
        ".....kkkkkk.....",
        "....kwWWWWwk....",
        "...kwk....kwk...",
        "...kWk....kWk...",
        "...kWk....kWk...",
        "..kkkkkkkkkkkk..",
        "..ksssssssssSk..",
        "..ksssskkssSSk..",
        "..ksssskkssSSk..",
        "..kssssskssSSk..",
        "..kssssskssSSk..",
        "..ksssssssSSSk..",
        "..kSSSSSSSSSSk..",
        "..kkkkkkkkkkkk..",
        "................",
    ],
    # Práctica: juego de memoria.
    "cartas": [
        "................",
        "..kkkkkkkk......",
        "..kTtTtTtk......",
        "..ktTtTtTk......",
        "..kTtTkkkkkkkk..",
        "..ktTtkcccccck..",
        "..kTtTkccsscck..",
        "..ktTtkcssssck..",
        "..kTtTkssssssk..",
        "..ktTtkcssssck..",
        "..kkkkkccsscck..",
        "......kcccccck..",
        "......kcccccck..",
        "......kkkkkkkk..",
        "................",
        "................",
    ],
    # Práctica: contador de caracteres.
    "contador": [
        "................",
        ".kkkkkkkkkkkkkk.",
        ".kcccccccccccck.",
        ".kcWWWWWWWWWcck.",
        ".kcccccccccccck.",
        ".kcWWWWWWWcccck.",
        ".kcccccccccccck.",
        ".kcWWWWWWWWWcck.",
        ".kcccccccccccck.",
        ".kcWWWWccccccck.",
        ".kcccccccccccck.",
        ".kcttttttWWWWck.",
        ".kcccccccccccck.",
        ".kkkkkkkkkkkkkk.",
        "................",
        "................",
    ],
    # Integrante del equipo: la "x" es el color de la remera.
    "jugador": [
        "...kkkkkk...",
        "..khhhhhhk..",
        ".khhhhhhhhk.",
        ".khpppppphk.",
        ".kpkppppkpk.",
        ".kppppppppk.",
        "..kppppppk..",
        "...kkkkkk...",
        "..kxxxxxxk..",
        ".kxxxxxxxxk.",
        ".kxxxxxxxxk.",
        ".kkkkkkkkkk.",
    ],
}


def validar():
    """Chequea que cada sprite tenga filas del mismo ancho y letras conocidas."""
    for nombre, filas in SPRITES.items():
        anchos = {len(f) for f in filas}
        if len(anchos) != 1:
            raise ValueError(f"{nombre}: filas de distinto ancho {sorted(anchos)}")
        for fila in filas:
            for letra in fila:
                if letra not in PALETA and letra not in ".x":
                    raise ValueError(f"{nombre}: letra desconocida {letra!r}")


def a_svg_paths(nombre, colores_extra=None):
    """Devuelve (ancho, alto, [(color, d), ...]): un path por color."""
    filas = SPRITES[nombre]
    paleta = dict(PALETA)
    if colores_extra:
        paleta.update(colores_extra)
    por_color = {}
    for y, fila in enumerate(filas):
        x = 0
        while x < len(fila):
            letra = fila[x]
            if letra == ".":
                x += 1
                continue
            inicio = x
            while x < len(fila) and fila[x] == letra:
                x += 1
            largo = x - inicio
            por_color.setdefault(paleta[letra], []).append(f"M{inicio} {y}h{largo}v1h-{largo}z")
    return len(filas[0]), len(filas), [(c, "".join(d)) for c, d in por_color.items()]


if __name__ == "__main__":
    validar()
    print("sprites ok:", ", ".join(SPRITES))
