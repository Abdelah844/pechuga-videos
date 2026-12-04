# Vídeo extra (idea del dueño, 4 dic): "Las notas de Pechuga" (SIN voz). Tipo: situación.
# Gracia: Pechuga suspende casi todo… pero en "Press banca" saca un 10 y sigue yendo al gym.
# Remate: «Estudio después de pierna» (y Pechuga nunca hace pierna).
#   python3 video_notas.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_notas.py          -> crea videos/notas.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, ritmo, mancuerna, manos = v29.cartel, v29.flash, v29.ritmo, v29.mancuerna, v29.manos

SALIDA = "videos/notas.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (200, 200, 210)
TINTA_ROJA = (210, 30, 30)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")

NOTAS = [("Matemáticas", "2"), ("Lengua", "3"), ("Inglés", "1"), ("Historia", "2"), ("Press banca", "10")]


def boletin(img, cx, cy, escala, mostradas, t_sello=None):
    """Hoja de notas. 'mostradas' = cuántas notas se ven (puede ser decimal para la aparición)."""
    hoja = Image.new("RGBA", (760, 900), (0, 0, 0, 0))
    d = ImageDraw.Draw(hoja)
    d.rounded_rectangle([0, 0, 759, 899], 20, fill=(250, 248, 240), outline=(0, 0, 0), width=8)
    d.text((380, 80), "BOLETÍN DE NOTAS", font=fuente(52), fill=(30, 30, 40), anchor="mm")
    d.line([50, 135, 710, 135], fill=(30, 30, 40), width=5)
    for k, (asig, nota) in enumerate(NOTAS):
        if k >= mostradas:
            break
        y = 220 + k * 140
        es10 = nota == "10"
        d.text((60, y), asig, font=fuente(54), fill=(30, 30, 40), anchor="lm")
        color = VERDE if es10 else TINTA_ROJA
        d.text((640, y), nota, font=fuente(84), fill=color, anchor="mm")
        if not es10:  # círculo rojo de profe
            d.ellipse([580, y - 55, 700, y + 55], outline=TINTA_ROJA, width=6)
        d.line([50, y + 65, 710, y + 65], fill=(215, 210, 200), width=3)
    if escala != 1.0:
        hoja = hoja.resize((int(760 * escala), int(900 * escala)), Image.LANCZOS)
    img.paste(hoja, (int(cx - hoja.width / 2), int(cy - hoja.height / 2)), hoja)


def escena1(i):  # gancho: le dan las notas
    t = i / FPS
    img = FONDO.copy()
    sx = 6 * math.sin(t * 40) if t > 1.2 else 0
    pegar(img, ORGULLO if t < 1.2 else MIEDO, 330 + sx, 1660, 0.8)
    texto(img, "Pechuga recibe las notas…", Y, tam=80, color=P.AMARILLO)
    boletin(img, 770, 1080, 0.55, 5)  # ya se ven los círculos rojos
    if t > 1.2:
        texto(img, "y no son de músculo", 560, tam=64)
    return flash(img, i)


def escena2(i):  # las notas, una a una
    t = i / FPS
    img = FONDO.copy()
    mostradas = int(t / 0.6) + 1
    z = 1.0 + 0.03 * math.sin(t * 20) if mostradas >= 5 else 1.0
    boletin(img, W / 2 - 60, 1000, 0.95 * z, mostradas)
    texto(img, "Sus notas:", Y, tam=90, color=P.AMARILLO)
    return flash(img, i)


def escena3(i):  # bronca en casa
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 8 * math.sin(t * 45)
    pegar(img, MIEDO, W / 2 - 60 + sx, 1660, 0.95)
    texto(img, "En casa:", Y, tam=90, color=P.AMARILLO)
    if t > 0.4:
        cartel(d, W / 2 - 60, 560, "«¡SE ACABÓ EL GYM!»", P.ROJO)
    if t > 1.6:
        texto(img, "Pechuga: «Vale…»", 700, tam=64)
    return flash(img, i)


def escena4(i):  # 10 minutos después, en el gym
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cx, base, s = W / 2 - 60, 1660, 0.95
    arriba = (t % 1.0) < 0.5
    pegar(img, FLEX if arriba else ORGULLO, cx, base, s)
    for k, (x, y) in enumerate(manos(cx, base, s, arriba)):
        mancuerna(d, x, y, "", 1.0)
    texto(img, "Pechuga, 10 minutos después:", Y, tam=74, color=P.AMARILLO)
    if t > 1.2:
        cartel(d, W / 2 - 60, 600, "«Estudio después de pierna»", AZUL)
    if t > 2.4:
        texto(img, "(nunca hace pierna)", 700, tam=56, color=GRIS)
    return flash(img, i)


def escena5(i):  # pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, FLEX, 400 + 5 * math.sin(t * 6), 1660, 0.85)
    texto(img, "¿Qué va primero?", Y, tam=88, color=P.AMARILLO)
    if t > 0.3:
        cartel(d, 280, 640, "ESTUDIAR", AZUL)
    if t > 0.6:
        cartel(d, 760, 640, "GYM", P.ROJO)
    if t > 1.0:
        texto(img, "Contesta en comentarios", 780, tam=62)
    return flash(img, i)


# Cortes en múltiplos de 0,5 s (ritmo de 120 ppm). Total 17 s.
ESCENAS = [(escena1, 3.0), (escena2, 4.0), (escena3, 3.0), (escena4, 4.0), (escena5, 3.0)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.9)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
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
