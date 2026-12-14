# Vídeo 2026-12-14: "La mochila del gym de Pechuga" (SIN voz). Tipo: situación.
# El calendario pedía «Pechuga responde #2», pero vidIQ tiene 1 crédito y leer comentarios
# cuesta 5. Por eso se hace una situación del gym (como dice la tarea).
# Formato «Adivina» + contador 1/3-3/3: «¿Qué se le OLVIDA?» A) La toalla / B) El agua / C) Las zapatillas.
#   1. Gancho + apuesta A / B / C.
#   2. 1/3: seis batidos de proteína (caen en la mochila, contador).
#   3. 2/3: un espejo… para mirarse la pechuga.
#   4. 3/3: la mochila pesa 40 kg («su mejor entreno del día»).
#   5. Llega al gym… respuesta: C) ¡LAS ZAPATILLAS! «Bah… si no hago pierna».
#      Pregunta: «¿Qué se te olvida a ti?» Bucle: «Mañana: 7 batidos…».
#   python3 video_2026-12-14.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-14.py          -> crea videos/2026-12-14.mp4 (ritmo propio + «ding»)
import math, os, subprocess, sys
from PIL import ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-14.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (110, 110, 120)
MORADO = (130, 70, 170)
NEGRO = (0, 0, 0)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
MIEDO_ARRIBA = P.dibujar(cara="miedo", brazos="arriba")


def mochila(d, cx, base, s=1.0, abierta=True):
    """Mochila azul con «GYM» escrito."""
    w, h = 300 * s, 340 * s
    d.arc([cx - 90 * s, base - h - 90 * s, cx + 90 * s, base - h + 60 * s], 180, 360, fill=NEGRO, width=int(22 * s))
    d.rounded_rectangle([cx - w / 2, base - h, cx + w / 2, base], int(50 * s), fill=(40, 70, 140),
                        outline=NEGRO, width=8)
    d.rounded_rectangle([cx - w / 2 + 40 * s, base - h * 0.45, cx + w / 2 - 40 * s, base - 25 * s],
                        int(25 * s), fill=(55, 95, 175), outline=NEGRO, width=6)
    d.text((cx, base - h * 0.25), "GYM", font=fuente(int(62 * s)), fill="white", anchor="mm",
           stroke_width=4, stroke_fill=NEGRO)
    if abierta:
        d.ellipse([cx - w / 2 + 20, base - h - 25 * s, cx + w / 2 - 20, base - h + 25 * s], fill=(15, 25, 50),
                  outline=NEGRO, width=6)


def batido(d, x, y, s=1.0):
    """Bote de batido de proteína (shaker)."""
    d.rounded_rectangle([x - 38 * s, y - 70 * s, x + 38 * s, y + 70 * s], int(14 * s), fill=(240, 240, 245),
                        outline=NEGRO, width=6)
    d.rectangle([x - 38 * s, y - 10 * s, x + 38 * s, y + 70 * s], fill=(150, 95, 60), outline=NEGRO, width=6)
    d.rectangle([x - 42 * s, y - 95 * s, x + 42 * s, y - 70 * s], fill=P.ROJO, outline=NEGRO, width=6)


def espejo(d, x, y):
    d.rounded_rectangle([x - 150, y - 230, x + 150, y + 230], 40, fill=(150, 110, 60), outline=NEGRO, width=8)
    d.rounded_rectangle([x - 120, y - 200, x + 120, y + 200], 30, fill=(190, 225, 245), outline=NEGRO, width=5)
    d.line([x - 80, y - 150, x - 20, y - 90], fill="white", width=10)


def zapatilla(d, x, y, s=1.0):
    d.polygon([(x - 120 * s, y), (x - 120 * s, y - 60 * s), (x - 20 * s, y - 70 * s), (x + 40 * s, y - 30 * s),
               (x + 120 * s, y - 25 * s), (x + 125 * s, y)], fill="white", outline=NEGRO)
    d.rectangle([x - 125 * s, y - 8 * s, x + 128 * s, y + 18 * s], fill=P.ROJO, outline=NEGRO, width=5)
    for k in range(3):
        d.line([x - 40 * s + k * 25 * s, y - 60 * s, x - 20 * s + k * 25 * s, y - 40 * s], fill=NEGRO, width=5)


def corazon(d, x, y, r):
    d.ellipse([x - r, y - r, x, y], fill=P.ROJO)
    d.ellipse([x, y - r, x + r, y], fill=P.ROJO)
    d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=P.ROJO)


def apuesta(d, y):
    cartel(d, 480, y, "A) La toalla", GRIS)
    cartel(d, 480, y + 115, "B) El agua", AZUL)
    cartel(d, 480, y + 230, "C) Las zapatillas", MORADO)


def contador(d, n):
    cartel(d, 140, Y - 120, f"{n}/3", P.ROJO)


def escena1(i):  # gancho: ¿Qué se le OLVIDA? A / B / C
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, NORMAL if int(t * 3) % 2 else ORGULLO, 330, 1660, 0.75)
    mochila(d, 720, 1600, 1.0)
    texto(img, "Pechuga prepara la mochila del gym", Y - 20, tam=70, color=P.AMARILLO)
    texto(img, "¿Qué se le OLVIDA?", Y + 160, tam=74)
    if i == 0 or t > 0.5:
        apuesta(d, Y + 330)
    return flash(img, i)


def escena2(i):  # 1/3: seis batidos de proteína
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, ORGULLO, 300, 1660, 0.75)
    mochila(d, 720, 1600, 1.0)
    n = min(6, int(t / 0.4) + 1)  # cae uno cada 0,4 s
    caida = (t % 0.4) / 0.4 if n < 6 else 1
    if n <= 6 and caida < 1:
        batido(d, 720, 700 + 450 * caida, 0.9)
    contador(d, 1)
    texto(img, f"Batidos de proteína: {n}", Y, tam=70)
    if t > 2.4:
        cartel(d, 540, Y + 200, "«Por si acaso»", AZUL)
    return flash(img, i)


def escena3(i):  # 2/3: un espejo… para mirarse la pechuga
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    espejo(d, 760, 1150)
    pegar(img, FLEX if int(t * 3) % 2 else ORGULLO, 330, 1660, 0.75)
    pegar(img, ORGULLO, 760, 1330, 0.4)  # su reflejo
    contador(d, 2)
    texto(img, "Un espejo de mano…", Y, tam=70)
    if t > 1.2:
        texto(img, "para mirarse la PECHUGA", Y + 110, tam=66, color=P.AMARILLO)
        for k in range(3):
            a = t * 3 + k * 2.1
            corazon(d, 560 + 140 * math.cos(a), 850 + 50 * math.sin(a), 32)
    return flash(img, i)


def escena4(i):  # 3/3: la mochila pesa 40 kg
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    texto(img, "La mochila pesa:", Y, tam=70)
    texto(img, "40 kg", Y + 100, tam=110, color=P.AMARILLO)
    tiembla = 10 * math.sin(t * 45) if t > 0.6 else 0
    cx = 520
    pegar(img, MIEDO_ARRIBA, cx + tiembla, 1660, 0.8)
    sube = min(1, t / 0.8)
    mochila(d, cx + tiembla, 1400 - 300 * sube, 0.75, abierta=False)
    if t > 1.8:
        cartel(d, 540, Y + 290, "Su mejor entreno del día", VERDE)
    return flash(img, i)


RESPUESTA = 1.4  # segundo de la escena 5 en el que sale la respuesta


def escena5(i):  # llega al gym… respuesta: C) ¡LAS ZAPATILLAS! + pregunta encima + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < RESPUESTA:
        texto(img, "Llega al gym y…", Y, tam=74)
        x = 900 - 420 * min(1, t / 0.9)
        pegar(img, ORGULLO, x, 1660 - 15 * abs(math.sin(t * 9)), 0.75)
        if t > 0.9:
            d.text((560, 1560), "?", font=fuente(140), fill=P.AMARILLO, anchor="mm",
                   stroke_width=8, stroke_fill=NEGRO)
    else:
        sx = 8 * math.sin(t * 40) if t < RESPUESTA + 0.5 else 0
        pegar(img, MIEDO if t < RESPUESTA + 1.0 else ORGULLO, 480 + sx, 1660, 0.75)
        cartel(d, 480, Y + 20, "C) ¡LAS ZAPATILLAS!", MORADO)
        zapatilla(d, 770, 1560, 1.2)
        d.line([600, 1430, 940, 1600], fill=P.ROJO, width=18)
        d.line([600, 1600, 940, 1430], fill=P.ROJO, width=18)
        if t > RESPUESTA + 1.0:
            cartel(d, 480, Y + 140, "«Bah… si no hago pierna»", P.ROJO)
        if t > RESPUESTA + 1.8:
            texto(img, "¿Qué se te olvida a ti?", Y + 240, tam=72, color=P.AMARILLO)
        if t > RESPUESTA + 2.7:  # bucle: vuelve a preparar la mochila
            cartel(d, 480, 900, "Mañana: 7 batidos…", AZUL)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.2), (escena3, 3.2), (escena4, 3.3), (escena5, 4.8)]
DING = 3.0 + 3.2 + 3.2 + 3.3 + RESPUESTA  # segundo del vídeo en el que sale la respuesta


def audio(total, ruta):
    """Ritmo propio + «ding» hecho con ffmpeg (sin música con derechos)."""
    ritmo(total, "tmp_ritmo.wav")
    expr = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    ms = int(DING * 1000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_ritmo.wav",
                    "-f", "lavfi", "-t", "0.8", "-i", f"aevalsrc={expr}:s=44100",
                    "-filter_complex", f"[0:a]volume=0.5[r];[1:a]adelay={ms}|{ms},volume=0.8,apad[b];"
                    "[r][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.9)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        ESCENAS[1][0](int(1.0 * FPS)).convert("RGB").save("prueba/2a.png")
        ESCENAS[4][0](int(1.0 * FPS)).convert("RGB").save("prueba/5a.png")
        ESCENAS[4][0](int(2.6 * FPS)).convert("RGB").save("prueba/5b.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    audio(total, "tmp_audio.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_audio.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    for fn, dur in ESCENAS:
        for i in range(int(round(dur * FPS))):
            p.stdin.write(fn(i).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove("tmp_audio.wav")
    print("hecho:", SALIDA)
