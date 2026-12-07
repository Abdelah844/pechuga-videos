# Vídeo 2026-12-07: "El error de Pechuga en el press banca 😬" (SIN voz). Tipo: enseñar. Del calendario.
# Gancho: «DEJA de hacer esto» + «¿Ves el error?» (A: el peso / B: la bajada). La respuesta sale al final.
# Consejo (correcto): no rebotes la barra en el pecho. Bájala controlada (unos 2 s), toca suave y sube.
# Con el rebote empuja el impulso, no el músculo, y el esternón sufre.
#   python3 video_2026-12-07.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-07.py          -> crea videos/2026-12-07.mp4 (ritmo propio + «boing»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-07.mp4"
Y = 330
GRIS = (210, 210, 220)
VERDE = (60, 160, 70)
AZUL = (40, 120, 220)
CX, BASE, S = 520, 1640, 0.85
TOP = BASE - 900 * S           # parte de arriba de la imagen de Pechuga
Y_ARRIBA = TOP + 100           # barra arriba (brazos estirados, por detrás de la cabeza)
Y_PECHO = TOP + 400 * S        # barra apoyada en el pecho

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
MIEDO_ARR = P.dibujar(cara="miedo", brazos="arriba")
ORG_ARR = P.dibujar(cara="orgulloso", brazos="arriba")
ORGULLO = P.dibujar(cara="orgulloso")
APLASTADO = P.dibujar(pecho=1.25, cara="miedo")  # el pecho se aplasta con el golpe


def banco(d):
    d.rounded_rectangle([CX - 170, TOP + 60, CX + 170, BASE - 120], 40, fill=(60, 60, 72),
                        outline=(0, 0, 0), width=7)


def barra(d, y, discos=2):
    ancho = 360
    d.line([CX - ancho, y, CX + ancho, y], fill=(200, 200, 210), width=18)
    for s in (-1, 1):
        for k in range(discos):
            px = CX + s * (ancho - 40 - k * 42)
            d.rounded_rectangle([px - 18, y - 130, px + 18, y + 130], 8, fill=(40, 40, 45),
                                outline=(0, 0, 0), width=5)


def escena_press(img, y_barra, discos, pj_arriba, pj_abajo):
    """Pechuga tumbada en el banco (vista desde arriba). Barra por detrás si está arriba."""
    d = ImageDraw.Draw(img)
    banco(d)
    abajo = y_barra > (Y_ARRIBA + Y_PECHO) / 2
    if not abajo:
        barra(d, y_barra, discos)
    pegar(img, pj_abajo if abajo else pj_arriba, CX, BASE, S)
    if abajo:
        barra(d, y_barra, discos)
    return d


def escena1(i):  # gancho: carga discos y más discos. ¿Ves el error? A / B
    t = i / FPS
    img = FONDO.copy()
    discos = 2 + min(2, int(t / 0.9))
    kg = {2: 60, 3: 80, 4: 100}[discos]
    d = escena_press(img, Y_ARRIBA, discos, ORG_ARR, NORMAL)
    texto(img, "DEJA de hacer esto", Y - 10, tam=82, color=P.ROJO)
    texto(img, "¿Ves el error?", Y + 120, tam=70)
    cartel(d, 245, 660, "A) El peso", AZUL)
    cartel(d, 700, 660, "B) La bajada", VERDE)
    z = 1 + 0.25 * math.exp(-((t % 0.9) * 9))
    d.text((CX, 820), f"{kg} kg", font=fuente(int(80 * z)), fill=P.AMARILLO, anchor="mm",
           stroke_width=8, stroke_fill=(0, 0, 0))
    return flash(img, i)


def escena2(i):  # la deja caer de golpe… ¡BOING! rebota en la pechuga
    t = i / FPS
    img = FONDO.copy()
    ciclo = 1.2
    f = (t % ciclo) / ciclo
    n = int(t / ciclo) + 1
    if f < 0.3:     # cae de golpe
        y = Y_ARRIBA + (Y_PECHO - Y_ARRIBA) * (f / 0.3) ** 2
    elif f < 0.45:  # golpe en el pecho
        y = Y_PECHO
    else:           # sale disparada hacia arriba
        y = Y_PECHO - (Y_PECHO - Y_ARRIBA) * math.sin((f - 0.45) / 0.55 * math.pi / 2)
    golpe = 0.3 <= f < 0.45
    d = escena_press(img, y, 4, ORG_ARR, APLASTADO if golpe else MIEDO)
    texto(img, "La baja de golpe…", Y, tam=80)
    if golpe or 0.45 <= f < 0.6:
        z = 1.3 if golpe else 1.0
        d.text((CX + 30, 760), "¡BOING!", font=fuente(int(110 * z)), fill=P.AMARILLO, anchor="mm",
               stroke_width=10, stroke_fill=P.ROJO)
    cartel(d, 400, 1560, f"Repeticiones: {n}", P.ROJO)
    return flash(img, i)


def escena3(i):  # el giro: 20 repeticiones… y el pecho trabajó 0
    t = i / FPS
    img = FONDO.copy()
    f = (t * 3) % 1  # rebota rapidísimo
    y = Y_PECHO - (Y_PECHO - Y_ARRIBA) * abs(math.sin(f * math.pi))
    d = escena_press(img, y, 4, ORG_ARR, APLASTADO if f < 0.12 or f > 0.88 else ORGULLO)
    n = min(20, 4 + int(t * 6))
    texto(img, f"¡{n} repeticiones!", Y, tam=84, color=P.AMARILLO)
    if t > 1.8:
        texto(img, "Pero su pecho trabajó…", Y + 115, tam=60)
        cartel(d, 400, 700, "¿Cuánto?", (90, 90, 100))
    if t > 2.6:
        texto(img, "CASI NADA", 820, tam=96, color=P.ROJO)
    return flash(img, i)


def escena4(i):  # respuesta (B) + consejo + pregunta encima. Bucle: vuelve a cargar discos.
    t = i / FPS
    img = FONDO.copy()
    # baja en 2 s, toca suave, sube en 1 s (60 kg)
    c = t % 3.2
    if c < 2.0:
        y = Y_ARRIBA + (Y_PECHO - Y_ARRIBA) * (c / 2.0)
    elif c < 2.2:
        y = Y_PECHO
    else:
        y = Y_PECHO - (Y_PECHO - Y_ARRIBA) * ((c - 2.2) / 1.0)
    d = escena_press(img, y, 2, ORG_ARR, ORGULLO)
    texto(img, "Error B: REBOTAR la barra", Y - 10, tam=58, color=P.ROJO)
    texto(img, "Así SÍ: baja en 2 s, toca suave y sube", Y + 90, tam=54, color=VERDE)
    if c < 2.0:
        cartel(d, 400, 1560, f"Bajando: {1 + int(c)}…", AZUL)
    if t > 1.5:
        texto(img, "Trabaja el pecho, no el rebote", 650, tam=50, color=GRIS)
    if t > 3.0:
        cartel(d, 260, 810, "SÍ", P.ROJO)
        cartel(d, 680, 810, "NO", VERDE)
        texto(img, "¿Tú rebotas la barra?", 880, tam=66, color=P.AMARILLO)
    return flash(img, i)


ESCENAS = [(escena1, 3.5), (escena2, 3.6), (escena3, 3.5), (escena4, 6.0)]
BOINGS = [1.2 * k + 0.36 for k in range(3)]  # golpes de la escena 2 (en segundos del vídeo)
BOINGS = [3.5 + b for b in BOINGS]


def boing(total, ruta):
    """Ritmo propio + sonido «boing» hecho con ffmpeg en cada golpe."""
    ritmo(total, "tmp_ritmo.wav")
    expr = "0.5*sin(2*PI*(180*t+40*sin(2*PI*14*t)))*exp(-6*t)"
    entradas = ["-i", "tmp_ritmo.wav"]
    filtros, etiquetas = [], ["[0:a]volume=0.8[r]"],
    for k, b in enumerate(BOINGS):
        entradas += ["-f", "lavfi", "-t", "0.6", "-i", f"aevalsrc={expr}:s=44100"]
        etiquetas.append(f"[{k + 1}:a]adelay={int(b * 1000)}|{int(b * 1000)},apad[b{k}]")
    mezcla = "[r]" + "".join(f"[b{k}]" for k in range(len(BOINGS)))
    filtro = ";".join(etiquetas) + f";{mezcla}amix=inputs={len(BOINGS) + 1}:duration=first:normalize=0," \
                                   "alimiter=limit=0.95[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entradas, "-filter_complex", filtro,
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.85)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        ESCENAS[1][0](int(0.4 * FPS)).convert("RGB").save("prueba/2b.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    boing(total, "tmp_audio.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_audio.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    for fn, dur in ESCENAS:
        for i in range(int(dur * FPS)):
            p.stdin.write(fn(i).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove("tmp_audio.wav")
    print("hecho:", SALIDA)
