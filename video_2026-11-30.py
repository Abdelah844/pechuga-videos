# Vídeo 2026-11-30: "4 tipos de gente en el gym" (SIN voz). Tipo: participación.
# Pechuga hace de los 4: el del móvil, el que grita, el que graba y el que no recoge.
#   python3 video_2026-11-30.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-11-30.py          -> crea videos/2026-11-30.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, mancuerna, manos, ritmo = v29.cartel, v29.flash, v29.mancuerna, v29.manos, v29.ritmo

SALIDA = "videos/2026-11-30.mp4"
Y = 330  # títulos más abajo para que no se corten en la cuadrícula del perfil
AZUL = (90, 170, 255)
VERDE = (60, 160, 70)
MORADO = (150, 90, 200)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
CHETADO = P.dibujar(pecho=1.5, cara="orgulloso", brazos="arriba")


def numero(d, n, color, x=150, y=600):
    """Círculo grande con el número del tipo."""
    d.ellipse([x - 85, y - 85, x + 85, y + 85], fill=color, outline=(0, 0, 0), width=9)
    d.text((x, y), str(n), font=fuente(110), fill="white", anchor="mm",
           stroke_width=6, stroke_fill=(0, 0, 0))


def cabecera(img, d, n, nombre, color, t):
    numero(d, n, color)
    texto(img, nombre, Y, tam=84, color=color)
    texto(img, "4 tipos de gente en el gym", Y - 110, tam=50)


def movil(d, x, y, z=1.0):
    d.rounded_rectangle([x - 45 * z, y - 75 * z, x + 45 * z, y + 75 * z], 14, fill=(30, 30, 36),
                        outline=(0, 0, 0), width=6)
    d.rounded_rectangle([x - 33 * z, y - 60 * z, x + 33 * z, y + 60 * z], 8, fill=(120, 200, 255))


def banco(d, x0=180, x1=760, y=1330):
    d.rectangle([x0, y, x1, y + 60], fill=(40, 40, 46), outline=(0, 0, 0), width=6)
    d.rectangle([x0 + 40, y + 60, x0 + 70, 1480], fill=(30, 30, 34))
    d.rectangle([x1 - 70, y + 60, x1 - 40, 1480], fill=(30, 30, 34))


def reloj(d, cx, cy, txt):
    d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], fill="white", outline=(0, 0, 0), width=8)
    d.line([cx, cy, cx, cy - 55], fill=(0, 0, 0), width=8)
    d.line([cx, cy, cx + 40, cy + 15], fill=P.ROJO, width=8)
    d.text((cx, cy + 120), txt, font=fuente(50), fill=P.AMARILLO, anchor="mm",
           stroke_width=6, stroke_fill=(0, 0, 0))


def escena1(i):  # gancho + tipo 1: el del móvil
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < 1.0:  # primer segundo: la pregunta en grande y los 4 números
        for k, c in enumerate([AZUL, P.ROJO, MORADO, VERDE]):
            numero(d, k + 1, c, x=180 + k * 210, y=900 + 20 * math.sin(t * 12 + k))
        pegar(img, MIEDO, W / 2 - 40, 1660, 0.85)
        texto(img, "4 tipos de gente en el gym", Y, tam=84)
        texto(img, "¿Cuál eres tú?", Y + 220, tam=96, color=P.AMARILLO)
        return flash(img, i)
    banco(d)
    pegar(img, NORMAL, 440, 1700, 0.95)
    movil(d, 560, 1060)
    d.text((300, 960), "*scroll*", font=fuente(48), fill="white", anchor="mm",
           stroke_width=6, stroke_fill=(0, 0, 0))
    minutos = 1 + int((t - 1.0) * 12)
    reloj(d, 760, 720, f"{min(minutos, 25)} min")
    cabecera(img, d, 1, "EL DEL MÓVIL", AZUL, t)
    return flash(img, i - 30)


def escena2(i):  # tipo 2: el que grita
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 9 * math.sin(t * 60)
    arriba = int(t * 2.5) % 2 == 0
    cx, base, s = W / 2 - 60 + sx, 1660, 1.0
    pegar(img, FLEX if arriba else ORGULLO, cx, base, s)
    if arriba:
        for x, y in manos(cx, base, s, True):
            mancuerna(d, x, y, "", 0.55)
    tam = 96 + int(20 * abs(math.sin(t * 8)))
    d.text((580, 690), "¡AAAAAH!", font=fuente(tam), fill=P.ROJO, anchor="mm",
           stroke_width=9, stroke_fill=(0, 0, 0))
    if t > 1.2:
        cartel(d, 420, 1580, "Pesa: 2 kg", VERDE)
    cabecera(img, d, 2, "EL QUE GRITA", P.ROJO, t)
    return flash(img, i)


def escena3(i):  # tipo 3: el que graba (y tarda más grabando que entrenando)
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    # trípode con móvil a la izquierda
    d.line([200, 1100, 140, 1470], fill=(20, 20, 24), width=12)
    d.line([200, 1100, 260, 1470], fill=(20, 20, 24), width=12)
    d.line([200, 1100, 200, 1470], fill=(20, 20, 24), width=12)
    movil(d, 200, 1020, 1.2)
    if int(t * 2) % 2 == 0:
        d.ellipse([150, 800, 180, 830], fill=P.ROJO)
    d.text((240, 815), "REC", font=fuente(52), fill="white", anchor="mm",
           stroke_width=6, stroke_fill=(0, 0, 0))
    pose = [CHETADO, FLEX, ORGULLO][int(t * 1.5) % 3]
    pegar(img, pose, 620, 1680, 0.95)
    toma = 1 + int(t * 4)
    cartel(d, 620, 690, f"Toma {toma}", MORADO)
    if t > 1.5:
        texto(img, "Series hechas: 0", 1560, tam=56, color=P.AMARILLO, ancho=700)
    cabecera(img, d, 3, "EL QUE GRABA", MORADO, t)
    return flash(img, i)


def escena4(i):  # tipo 4: el que no recoge los discos
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    # barra en el suelo, cargadísima
    d.line([80, 1400, 640, 1400], fill=(190, 190, 200), width=20)
    for k in range(4):
        for x in (140 + k * 45, 580 - k * 45):
            d.rectangle([x - 18, 1400 - 150 + k * 20, x + 18, 1400 + 150 - k * 20],
                        fill=[P.ROJO, AZUL, P.AMARILLO, VERDE][k], outline=(0, 0, 0), width=5)
    # Pechuga se va silbando por la izquierda
    cx = 700 + max(0, t - 0.8) * 200
    pegar(img, ORGULLO, cx, 1700 + 8 * math.sin(t * 10), 0.65)
    if t > 0.8:
        d.text((cx - 150, 1000), "♪", font=fuente(90), fill="white", anchor="mm",
               stroke_width=6, stroke_fill=(0, 0, 0))
    if t > 1.6:
        cartel(d, 360, 1150, "Recoger: NUNCA", VERDE)
    cabecera(img, d, 4, "EL QUE NO RECOGE", VERDE, t)
    return flash(img, i)


def escena5(i):  # la gracia + pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    for k in range(12):  # rayos
        a = k * math.pi / 6 + t * 1.2
        d.polygon([(W / 2, 1150), (W / 2 + 1100 * math.cos(a), 1150 + 1100 * math.sin(a)),
                   (W / 2 + 1100 * math.cos(a + 0.16), 1150 + 1100 * math.sin(a + 0.16))],
                  fill=(80, 60, 95))
    pegar(img, CHETADO, W / 2 - 60, 1790, 0.9 * (1 + 0.1 * math.exp(-t * 8)))
    texto(img, "Pechuga es los 4 a la vez", Y - 60, tam=62, color=P.AMARILLO)
    if t > 0.6:
        texto(img, "¿Y tú? ¿Cuál eres?", Y + 110, tam=88)
    if t > 1.2:
        for k, c in enumerate([AZUL, P.ROJO, MORADO, VERDE]):
            numero(d, k + 1, c, x=180 + k * 210, y=720)
    if t > 1.6:
        texto(img, "Comenta tu número", 850, tam=62)
    return flash(img, i)


# Cortes en múltiplos de 0,5 s (ritmo de 120 ppm)
ESCENAS = [(escena1, 4.0), (escena2, 3.0), (escena3, 3.5), (escena4, 3.5), (escena5, 4.0)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.6)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](10).convert("RGB").save("prueba/0.png")  # el primer segundo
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
