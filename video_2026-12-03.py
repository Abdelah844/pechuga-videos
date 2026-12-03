# Vídeo 2026-12-03: "Pechuga entrena lo que tú digas" (SIN voz). Tipo: participación (votación).
# A = ESPALDA, B = BRAZO. Mañana (4 dic) sale el resultado.
#   python3 video_2026-12-03.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-03.py          -> crea videos/2026-12-03.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-03.mp4"
Y = 330  # título más abajo para que no se corte en la cuadrícula del perfil
AZUL = (40, 120, 220)
GRIS = (200, 200, 210)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
CHETADO = P.dibujar(pecho=1.3, cara="orgulloso", brazos="arriba")


def tachar(d, x, y, ancho=230):
    for s in (-1, 1):
        d.line([x - ancho, y - s * 70, x + ancho, y + s * 70], fill=P.ROJO, width=22)


def girar(pj, t):
    """Pechuga da vueltas buscando su espalda (se estrecha como si girara)."""
    f = abs(math.cos(t * 4))
    ancho = max(40, int(pj.width * f))
    img = pj.resize((ancho, pj.height), Image.LANCZOS)
    if math.cos(t * 4) < 0:
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    return img


def escena1(i):  # gancho: mañana Pechuga entrena… (pecho no)
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, ORGULLO if t < 1.5 else MIEDO, W / 2 - 60, 1660, 0.95)
    texto(img, "Mañana Pechuga entrena…", Y, tam=84, color=P.AMARILLO)
    cartel(d, W / 2 - 60, 620, "PECHO", P.ROJO)
    if t > 1.2:
        tachar(d, W / 2 - 60, 620, 160)
        texto(img, "(no: lleva 9 días seguidos)", 730, tam=56, color=GRIS)
    return flash(img, i)


def escena2(i):  # opción A: espalda
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, girar(MIEDO, t), W / 2 - 60, 1660, 0.95)
    cartel(d, W / 2 - 60, Y + 50, "A = ESPALDA", AZUL)
    if t > 0.6:
        texto(img, "«¿Dónde está mi espalda?»", 520, tam=64)
    if t > 1.8:
        texto(img, "Nunca la ha visto", 720, tam=56, color=GRIS)
    return flash(img, i)


def escena3(i):  # opción B: brazo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    late = 1 + 0.04 * math.sin(t * 10)
    pegar(img, FLEX, W / 2 - 60, 1660, 0.95 * late)
    cartel(d, W / 2 - 60, Y + 50, "B = BRAZO", P.ROJO)
    if t > 0.6:
        texto(img, "Bíceps y tríceps", 520, tam=64)
    if t > 1.8:
        texto(img, "(sí, existen)", 620, tam=56, color=GRIS)
    return flash(img, i)


def escena4(i):  # duelo: tú decides, Pechuga suda
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    d.rectangle([0, 580, W / 2 - 60, 1480], fill=(35, 70, 130))
    d.rectangle([W / 2 - 60, 580, W, 1480], fill=(130, 40, 45))
    d.text((280, 720), "A", font=fuente(170), fill="white", anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
    d.text((740, 720), "B", font=fuente(170), fill="white", anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
    d.text((280, 860), "ESPALDA", font=fuente(56), fill="white", anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((740, 860), "BRAZO", font=fuente(56), fill="white", anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    mira = math.sin(t * 5) * 25
    pegar(img, MIEDO, W / 2 - 60 + mira, 1660, 0.95)
    for k in range(3):  # sudor
        fase = (t * 1.5 + k / 3) % 1
        gota(d, 330 + k * 140, 1000 + fase * 250)
    texto(img, "Tú decides. Él sufre.", Y, tam=84, color=P.AMARILLO)
    return flash(img, i)


def escena5(i):  # pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, CHETADO if t < 1.2 else FLEX, 400 + 5 * math.sin(t * 6), 1660, 0.85)
    texto(img, "Vota en comentarios:", Y, tam=84, color=P.AMARILLO)
    if t > 0.3:
        cartel(d, 300, 640, "A ESPALDA", AZUL)
    if t > 0.6:
        cartel(d, 740, 640, "B BRAZO", P.ROJO)
    if t > 1.0:
        texto(img, "Mañana lo hace", 780, tam=64)
    return flash(img, i)


# Cortes en múltiplos de 0,5 s (ritmo de 120 ppm). Total 16,5 s.
ESCENAS = [(escena1, 3.0), (escena2, 3.5), (escena3, 3.5), (escena4, 3.5), (escena5, 3.0)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.8)).convert("RGB").save(f"prueba/{n + 1}.png")
        fn, _ = ESCENAS[0]
        fn(0).convert("RGB").save("prueba/portada.png")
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
