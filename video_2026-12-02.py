# Vídeo 2026-12-02: "Así hace press banca Pechuga" (SIN voz). Tipo: gente normal vs. Pechuga.
#   python3 video_2026-12-02.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-02.py          -> crea videos/2026-12-02.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-02.mp4"
Y = 330
GRIS = (150, 150, 160)
VERDE = (60, 160, 70)
OSCURO = (25, 20, 35)

ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
MIEDO = P.dibujar(cara="miedo", brazos="arriba")


def banco(d, x, y):
    d.rounded_rectangle([x - 300, y - 40, x + 300, y + 10], 15, fill=(60, 60, 70), outline=(0, 0, 0), width=6)
    for px in (x - 240, x + 240):
        d.rectangle([px - 15, y + 10, px + 15, y + 200], fill=(90, 90, 100), outline=(0, 0, 0), width=5)


def barra(d, x, y, discos=1, ancho=380, dobla=0):
    # barra (si dobla > 0 se curva en los extremos)
    d.line([x - ancho, y + dobla, x, y, x + ancho, y + dobla], fill=(200, 200, 210), width=16, joint="curve")
    for s in (-1, 1):
        for k in range(discos):
            px = x + s * (ancho - 40 - k * 45)
            alto = 110 if discos <= 2 else 170
            d.rounded_rectangle([px - 20, y + dobla - alto, px + 20, y + dobla + alto], 8,
                                fill=(40, 40, 45), outline=(0, 0, 0), width=5)


def persona_normal(d, x, y, t):
    """Persona sencilla tumbada en el banco empujando la barra."""
    sube = 60 * (0.5 + 0.5 * math.sin(t * 3))
    d.ellipse([x - 270, y - 120, x - 170, y - 20], fill=(240, 200, 170), outline=(0, 0, 0), width=6)  # cabeza
    d.rounded_rectangle([x - 180, y - 100, x + 160, y - 30], 30, fill=GRIS, outline=(0, 0, 0), width=6)  # cuerpo
    d.line([x + 150, y - 60, x + 260, y + 120], fill=(50, 60, 90), width=30)  # piernas
    by = y - 260 - sube
    for bx in (x - 100, x + 20):  # brazos hacia la barra
        d.line([bx, y - 80, bx, by], fill=(240, 200, 170), width=24)
    barra(d, x - 40, by, discos=1)


def foco(img, t):
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    a = 0.15 * math.sin(t * 2)
    d.polygon([(W / 2 - 60, 0), (W / 2 + 60, 0), (W / 2 + 430 + 200 * a, 1800), (W / 2 - 430 + 200 * a, 1800)],
              fill=(255, 240, 170, 70))
    img.alpha_composite(capa)


def escena1(i):  # gente normal
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    banco(d, W / 2, 1350)
    persona_normal(d, W / 2, 1330, t)
    texto(img, "Cómo hace press banca la gente normal:", Y, tam=72)
    if t > 1.0:
        texto(img, "Calienta, 3 series y a casa", 620, tam=60, color=(200, 200, 210))
    return flash(img, i)


def escena2(i):  # Pechuga: foco, humo y mucha preparación
    t = i / FPS
    img = Image.new("RGBA", (W, H), OSCURO)
    foco(img, t)
    d = ImageDraw.Draw(img)
    for k in range(7):  # humo
        r = 120 + 30 * math.sin(t * 2 + k)
        x = 100 + k * 150
        d.ellipse([x - r, 1650 - r * 0.5, x + r, 1650 + r * 0.5], fill=(90, 85, 105))
    pegar(img, FLEX, W / 2, 1640 + 8 * math.sin(t * 20), 1.0)
    texto(img, "Cómo lo hace Pechuga:", Y, tam=84, color=P.AMARILLO)
    lista = ["Foco ✔", "Música épica ✔", "Grito de guerra ✔"]
    for n, linea in enumerate(lista):
        if t > 0.8 + n * 0.8:
            texto(img, linea, 600 + n * 90, tam=62)
    return flash(img.convert("RGB"), i)


def escena3(i):  # el momento: la barra con... 20 kg
    t = i / FPS
    img = Image.new("RGBA", (W, H), OSCURO)
    foco(img, t)
    d = ImageDraw.Draw(img)
    temblor = 10 * math.sin(t * 30)
    barra(d, W / 2, 960 + temblor, discos=0, dobla=40)  # detrás de Pechuga: parece que la sujeta
    pegar(img, MIEDO if t > 2.0 else FLEX, W / 2, 1640 + temblor, 1.0)
    texto(img, "*AAAAAAH*", 560, tam=90, color=P.ROJO)
    if t > 1.5:
        cartel(d, W / 2, 1780, "20 kg", P.ROJO)
    if t > 2.0:
        texto(img, "(solo es la barra… y le cuesta)", Y, tam=60, color=(220, 220, 230))
    return flash(img.convert("RGB"), i)


def escena4(i):  # pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    for k in range(12):  # rayos
        a = k * math.pi / 6 + t * 1.2
        d.polygon([(W / 2, 1150), (W / 2 + 1100 * math.cos(a), 1150 + 1100 * math.sin(a)),
                   (W / 2 + 1100 * math.cos(a + 0.16), 1150 + 1100 * math.sin(a + 0.16))],
                  fill=(80, 60, 95))
    pegar(img, ORGULLO, W / 2 - 60 + 5 * math.sin(t * 6), 1700, 0.95 * (1 + 0.1 * math.exp(-t * 8)))
    texto(img, "¿Tú cuál eres?", Y, tam=96, color=P.AMARILLO)
    if t > 0.5:
        cartel(d, 300, 640, "NORMAL", VERDE)
        cartel(d, 760, 640, "PECHUGA", P.ROJO)
    if t > 1.0:
        texto(img, "Contesta en comentarios", 780, tam=62)
    return flash(img, i)


ESCENAS = [(escena1, 3.5), (escena2, 4.0), (escena3, 4.0), (escena4, 3.5)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.8)).convert("RGB").save(f"prueba/{n + 1}.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    ritmo(total, "tmp_ritmo.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_ritmo.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    for fn, dur in ESCENAS:
        for i in range(int(dur * FPS)):
            p.stdin.write(fn(i).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove("tmp_ritmo.wav")
    print("hecho:", SALIDA)
