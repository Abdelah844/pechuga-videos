# Vídeo 2026-12-23: "Cuando el gym cierra en Nochebuena" (SIN voz). Tipo: situación.
# Del calendario: fila del 24 dic (fecha especial: cae antes del próximo vídeo, el viernes 25).
# Formato «Adivina» + contador 1/3-3/3: «¿Qué hace Pechuga?» A) Se va a casa / B) Llora / C) Entrena IGUAL.
#   1. Gancho: noche, nieve, la persiana del gym con el cartel «CERRADO POR FESTIVO». Apuesta A/B/C.
#   2. 1/3 Drama: llora a chorros. «¡¿Y MI PECHO?!»
#   3. 2/3 «Siento que se me ENCOGE» (el pecho se hace pequeño) -> consejo correcto:
#      «Tranquilo: 1 día sin gym NO te quita músculo. Descansar también ayuda a crecer».
#   4. 3/3 En casa: «Pero entonces… ve los REGALOS».
#   5. Respuesta: C) ¡ENTRENA IGUAL! Curl de regalos. Pregunta encima: «¿Entrenáis en Nochebuena? SÍ / NO».
#      Bucle: cae otro cartel «25 DIC: CERRADO» -> «¡NOOO!» (vuelve al drama del principio).
#   python3 video_2026-12-23.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-23.py          -> crea videos/2026-12-23.mp4 (ritmo propio + «ding»)
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import texto, pegar, fuente, gota, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")
cartel, flash, manos = v29.cartel, v29.flash, v29.manos
ritmo = import_module("video_2026-11-27b").ritmo
contador = import_module("video_2026-12-13").contador

SALIDA = "videos/2026-12-23.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
MORADO = (140, 70, 190)
BASE = 1665
SUELO = 1480


# ---------- fondos ----------
def fondo_calle():
    """Noche de invierno delante del gym, con la persiana bajada."""
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([0, y, W, y], fill=(int(15 + 25 * t), int(20 + 30 * t), int(45 + 45 * t)))
    d.rectangle([0, 880, W, SUELO], fill=(62, 52, 66))           # fachada
    for y in range(900, SUELO, 45):                                # ladrillos
        d.line([0, y, W, y], fill=(52, 44, 56), width=3)
    d.rounded_rectangle([170, 895, 450, 965], 14, fill=(30, 30, 40), outline=(0, 0, 0), width=6)
    d.text((310, 930), "GYM", font=fuente(52), fill=(120, 120, 130), anchor="mm")  # letrero apagado
    d.rectangle([60, 980, 560, SUELO], fill=(150, 155, 165), outline=(0, 0, 0), width=7)  # persiana
    for y in range(1010, SUELO, 32):
        d.line([66, y, 554, y], fill=(115, 120, 130), width=5)
    d.rectangle([100, 1030, 520, 1215], fill="white", outline=(0, 0, 0), width=6)  # cartel de papel
    d.text((310, 1090), "CERRADO", font=fuente(66), fill=P.ROJO, anchor="mm")
    d.text((310, 1165), "POR FESTIVO", font=fuente(46), fill=(0, 0, 0), anchor="mm")
    d.rectangle([0, SUELO, W, H], fill=(215, 225, 240))           # acera con nieve
    d.line([0, SUELO, W, SUELO], fill=(170, 180, 200), width=8)
    return img


def fondo_casa():
    """Salón con árbol de Navidad y regalos."""
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([0, y, W, y], fill=(int(95 + 30 * t), int(55 + 20 * t), int(45 + 15 * t)))
    d.rectangle([640, 880, 960, 1160], fill=(25, 35, 70), outline=(60, 35, 25), width=16)  # ventana
    d.line([800, 880, 800, 1160], fill=(60, 35, 25), width=10)
    d.line([640, 1020, 960, 1020], fill=(60, 35, 25), width=10)
    d.rectangle([0, SUELO, W, H], fill=(120, 80, 50))             # suelo de madera
    for x in range(0, W, 120):
        d.line([x, SUELO, x, H], fill=(100, 65, 40), width=4)
    d.line([0, SUELO, W, SUELO], fill=(70, 45, 30), width=8)
    # árbol
    d.rectangle([180, 1400, 230, SUELO], fill=(110, 70, 40), outline=(0, 0, 0), width=5)
    for k, (yt, half) in enumerate([(930, 120), (1060, 160), (1190, 200)]):
        d.polygon([(205, yt), (205 - half, yt + 230), (205 + half, yt + 230)], fill=(40, 130, 60),
                  outline=(0, 0, 0))
    for (bx, by, c) in [(160, 1110, P.ROJO), (250, 1180, P.AMARILLO), (130, 1300, AZUL),
                        (280, 1330, P.ROJO), (205, 1240, P.AMARILLO)]:
        d.ellipse([bx - 18, by - 18, bx + 18, by + 18], fill=c, outline=(0, 0, 0), width=4)
    d.polygon([(205, 880), (222, 920), (265, 920), (230, 945), (245, 990), (205, 962), (165, 990),
               (180, 945), (145, 920), (188, 920)], fill=P.AMARILLO, outline=(0, 0, 0))
    return img


CALLE = fondo_calle()
CASA = fondo_casa()

random.seed(7)
COPOS = [(random.uniform(0, W), random.uniform(0, H), random.uniform(60, 160), random.randint(5, 11))
         for _ in range(70)]


def nieve(d, t):
    for x0, y0, vel, r in COPOS:
        y = (y0 + vel * t) % H
        x = x0 + 15 * math.sin(t * 2 + y0)
        d.ellipse([x - r, y - r, x + r, y + r], fill="white")


# ---------- personaje ----------
NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
ENCOGE = [P.dibujar(pecho=1.0 - 0.05 * k, cara="miedo") for k in range(8)]  # 1.0 -> 0.65


def regalo(d, x, y, color, lazo, tam=1.0):
    a = int(60 * tam)
    d.rectangle([x - a, y - a, x + a, y + a], fill=color, outline=(0, 0, 0), width=6)
    d.rectangle([x - 10, y - a, x + 10, y + a], fill=lazo)
    d.rectangle([x - a, y - 10, x + a, y + 10], fill=lazo)
    d.ellipse([x - 40, y - a - 30, x - 2, y - a + 4], outline=lazo, width=10)
    d.ellipse([x + 2, y - a - 30, x + 40, y - a + 4], outline=lazo, width=10)


def lagrimas(d, cx, s, t):
    """Llora a chorros: dos fuentes de gotas que salen de los ojos."""
    for lado in (-1, 1):
        ex = cx + lado * 42 * s
        ey = BASE - 900 * s + 280 * s
        d.line([ex, ey, ex + lado * 10, ey + 120], fill=(120, 200, 255), width=14)
        for k in range(5):
            f = (t * 1.6 + k / 5) % 1
            gota(d, ex + lado * f * 330, ey - 140 * f + 520 * f * f, 18)


# ---------- escenas ----------
def escena1(i):  # gancho + apuesta
    t = i / FPS
    img = CALLE.copy()
    d = ImageDraw.Draw(img)
    bob = 6 * math.sin(t * 8)
    pegar(img, MIEDO, 760, BASE + bob, 0.72)
    nieve(d, t)
    texto(img, "Nochebuena en el gym:", Y - 130, tam=52, color=P.AMARILLO)
    texto(img, "«CERRADO POR FESTIVO»", Y - 50, tam=62)
    if t > 1.1:
        texto(img, "¿Qué hace Pechuga?", Y + 90, tam=58, color=P.AMARILLO)
        cartel(d, 480, Y + 235, "A) Se va a casa", AZUL)
        cartel(d, 480, Y + 350, "B) Llora", VERDE)
        cartel(d, 480, Y + 465, "C) Entrena IGUAL", MORADO)
    return flash(img, i)


def escena2(i):  # 1/3 drama
    t = i / FPS
    img = CALLE.copy()
    d = ImageDraw.Draw(img)
    tiembla = 9 * math.sin(t * 45)
    cx, s = 600 + tiembla, 0.8
    pegar(img, MIEDO, cx, BASE, s)
    lagrimas(d, cx, s, t)
    charco = min(1, t / 2.5)
    d.ellipse([cx - 340 * charco, BASE - 20, cx + 340 * charco, BASE + 40], fill=(120, 200, 255),
              outline=(60, 120, 200), width=5)
    nieve(d, t)
    contador(d, 1)
    texto(img, "Fase 1: el DRAMA", Y - 40, tam=64, color=P.AMARILLO)
    texto(img, "«¡¿Y MI PECHO?!»", Y + 80, tam=88)
    return flash(img, i)


CONSEJO3 = 1.5  # segundo de la escena 3 en que sale el consejo
DESCANSO3 = 2.3  # segundo de la escena 3 en que sale «Descansar…» y le vuelve el pecho
IDEA4 = 1.4     # segundo de la escena 4 en que ve los regalos


def escena3(i):  # 2/3 se encoge -> consejo
    t = i / FPS
    img = CALLE.copy()
    d = ImageDraw.Draw(img)
    k = min(len(ENCOGE) - 1, int(t / 1.4 * len(ENCOGE)))
    pegar(img, ENCOGE[k] if t < DESCANSO3 else ORGULLO, 600, BASE, 0.8)
    nieve(d, t)
    contador(d, 2)
    texto(img, "Fase 2:", Y - 70, tam=58, color=P.AMARILLO)
    texto(img, "«¡Se me ENCOGE!»", Y + 10, tam=70)
    if t > CONSEJO3:
        cartel(d, 540, Y + 170, "Tranquilo: 1 día sin gym", VERDE)
        cartel(d, 540, Y + 285, "NO te quita músculo", VERDE)
    if t > DESCANSO3:
        texto(img, "Descansar también ayuda a crecer", Y + 380, tam=46)
    return flash(img, i)


def escena4(i):  # 3/3 en casa: ve los regalos
    t = i / FPS
    img = CASA.copy()
    d = ImageDraw.Draw(img)
    regalo(d, 330, SUELO - 50, P.ROJO, P.AMARILLO, 0.8)
    regalo(d, 470, SUELO - 50, AZUL, "white", 0.8)
    pj = NORMAL if t < IDEA4 else ORGULLO
    pegar(img, pj, 740, BASE, 0.72)
    contador(d, 3)
    texto(img, "Fase 3: en casa…", Y - 40, tam=62, color=P.AMARILLO)
    texto(img, "Pero entonces… ve los REGALOS", Y + 70, tam=62)
    if t > IDEA4:  # brillo de idea
        for a in range(8):
            ang = a * math.pi / 4 + t * 2
            x, y = 400 + 110 * math.cos(ang), SUELO - 60 + 110 * math.sin(ang)
            d.line([x, y, x + 30 * math.cos(ang), y + 30 * math.sin(ang)], fill=P.AMARILLO, width=8)
        d.text((740, 940 + 10 * math.sin(t * 8)), "!", font=fuente(150), fill=P.AMARILLO, anchor="mm",
               stroke_width=8, stroke_fill=(0, 0, 0))
    return flash(img, i)


BUCLE5 = 3.3  # segundo de la escena 5 en que cae el cartel «25 DIC: CERRADO»
DING = 3.2 + 3.0 + 3.2 + 3.4  # «C) ¡ENTRENA IGUAL!» al empezar la escena 5


def escena5(i):  # respuesta + pregunta encima + bucle
    t = i / FPS
    img = CASA.copy()
    d = ImageDraw.Draw(img)
    cx, s = 560, 0.8
    if t < BUCLE5:
        arriba = int(t * 2.5) % 2 == 0
        pj = FLEX if arriba else ORGULLO
        pegar(img, pj, cx, BASE, s)
        for (x, y), (c, lz) in zip(manos(cx, BASE, s, arriba), [(P.ROJO, P.AMARILLO), (AZUL, "white")]):
            regalo(d, x, y, c, lz, 0.7)
    else:
        pegar(img, MIEDO, cx + 8 * math.sin(t * 50), BASE, s)
    texto(img, "C) ¡ENTRENA IGUAL!", Y - 120, tam=74, color=P.AMARILLO)
    texto(img, "Curl de REGALOS", Y - 10, tam=62)
    if t > 1.4:
        cartel(d, 540, Y + 150, "¿Entrenáis en Nochebuena?", VERDE)
        cartel(d, 540, Y + 265, "SÍ / NO", VERDE)
    if t > BUCLE5:  # bucle: cae otro cartel y vuelve el drama
        y = -200 + min(1, (t - BUCLE5) / 0.35) * 1060
        d.rectangle([660, y, 1000, y + 170], fill="white", outline=(0, 0, 0), width=6)
        d.text((830, y + 55), "25 DIC:", font=fuente(54), fill=(0, 0, 0), anchor="mm")
        d.text((830, y + 120), "CERRADO", font=fuente(54), fill=P.ROJO, anchor="mm")
        texto(img, "«¡NOOO!»", Y + 360, tam=80)
    return flash(img, i)


ESCENAS = [(escena1, 3.2), (escena2, 3.0), (escena3, 3.2), (escena4, 3.4), (escena5, 4.6)]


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
        escena5(int(2.5 * FPS)).convert("RGB").save("prueba/5a.png")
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
