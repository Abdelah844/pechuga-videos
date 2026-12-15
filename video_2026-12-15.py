# Vídeo 2026-12-15: "El que no recoge los discos" (SIN voz). Tipo: situación. Del calendario.
# Pechuga detective + formato «Adivina» + contador de pistas 1/3-3/3 + giro final.
#   1. Gancho: «Barra cargada. Nadie a la vista.» ¿Quién la dejó así? A) El del móvil / B) El que grita / C) Un fantasma.
#   2. Pista 1/3: una huella… de 3 dedos.
#   3. Pista 2/3: una pluma blanca en el banco.
#   4. Pista 3/3: la cámara de seguridad: una sombra con un pecho ENORME y patas finas.
#   5. Respuesta: D) ¡ERA PECHUGA! «Iba a volver…». Consejo: recoge tus discos.
#      Pregunta: «Etiqueta a uno así». Bucle: «Mañana: otra barra cargada…».
#   python3 video_2026-12-15.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-15.py          -> crea videos/2026-12-15.mp4 (ritmo propio + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-15.mp4"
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


def sombra(pj):
    """El personaje en negro (para la cámara de seguridad)."""
    a = pj.split()[-1]
    negro = Image.new("RGBA", pj.size, (20, 20, 25, 255))
    negro.putalpha(a)
    return negro


SOMBRA = sombra(P.dibujar(pecho=1.5))

COLORES = [P.ROJO, AZUL, VERDE, P.AMARILLO, P.ROJO]


def barra(d, y=1020):
    """Rack con la barra cargada de discos a los dos lados."""
    for x in (300, 780):  # postes del rack
        d.rectangle([x - 18, y - 140, x + 18, y + 480], fill=(70, 70, 80), outline=NEGRO, width=6)
    d.rectangle([110, y - 12, 970, y + 12], fill=(190, 190, 200), outline=NEGRO, width=5)
    for lado in (-1, 1):
        for k, c in enumerate(COLORES):
            x = 540 + lado * (330 + k * 30)
            hgt = 120 - k * 10
            d.rounded_rectangle([x - 13, y - hgt, x + 13, y + hgt], 6, fill=c, outline=NEGRO, width=5)


def lupa(d, x, y, r=90):
    d.line([x + r * 0.7, y + r * 0.7, x + r * 1.7, y + r * 1.7], fill=(120, 70, 30), width=26)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(200, 235, 255), outline=NEGRO, width=12)
    d.arc([x - r * 0.6, y - r * 0.6, x + r * 0.3, y + r * 0.3], 190, 260, fill="white", width=10)


def huella(d, x, y, s=1.0):
    """Huella de pollo: 3 dedos hacia delante y uno hacia atrás."""
    c = (150, 90, 30)
    for ang in (-40, 0, 40):
        a = math.radians(ang - 90)
        d.line([x, y, x + 80 * s * math.cos(a), y + 80 * s * math.sin(a)], fill=c, width=int(18 * s))
    d.line([x, y, x, y + 45 * s], fill=c, width=int(18 * s))


def pluma(d, x, y, giro=0.0):
    pts = []
    for k in range(24):
        a = 2 * math.pi * k / 24
        px, py = 40 * math.cos(a), 110 * math.sin(a)
        c, s = math.cos(giro), math.sin(giro)
        pts.append((x + px * c - py * s, y + px * s + py * c))
    d.polygon(pts, fill="white", outline=NEGRO)
    c, s = math.cos(giro), math.sin(giro)
    d.line([x + 150 * s, y - 150 * c, x - 110 * s, y + 110 * c], fill=NEGRO, width=6)


def apuesta(d, y):
    cartel(d, 480, y, "A) El del móvil", GRIS)
    cartel(d, 480, y + 115, "B) El que grita", AZUL)
    cartel(d, 480, y + 230, "C) Un fantasma", MORADO)


def contador(d, n):
    cartel(d, 170, Y - 120, f"Pista {n}/3", P.ROJO)


def escena1(i):  # gancho
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    barra(d)
    pegar(img, ORGULLO, 330, 1690, 0.6)
    lupa(d, 560 + 20 * math.sin(t * 4), 1420, 70)
    texto(img, "Barra cargada.", Y - 50, tam=70, color=P.AMARILLO)
    texto(img, "Nadie a la vista.", Y + 40, tam=70, color=P.AMARILLO)
    texto(img, "¿Quién la dejó así?", Y + 150, tam=74)
    if i == 0 or t > 0.5:
        apuesta(d, Y + 290)
    return flash(img, i)


def escena2(i):  # pista 1: huella de 3 dedos
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 1)
    texto(img, "Una huella…", Y, tam=70)
    lx = 760 - 200 * min(1, t / 1.0)
    lupa(d, lx, 1200, 160)
    huella(d, lx, 1230, 1.3)
    pegar(img, NORMAL, 260, 1690, 0.55)
    if t > 1.5:
        cartel(d, 540, Y + 140, "…de 3 dedos", AZUL)
    return flash(img, i)


def escena3(i):  # pista 2: pluma blanca
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 2)
    texto(img, "Una pluma BLANCA", Y, tam=74)
    cae = min(1, t / 1.4)
    pluma(d, 600 + 60 * math.sin(t * 5) * (1 - cae), 750 + 450 * cae, 0.5 * math.sin(t * 4) * (1 - cae) + 0.4)
    d.rounded_rectangle([380, 1330, 860, 1390], 15, fill=(60, 60, 70), outline=NEGRO, width=6)  # banco
    pegar(img, NORMAL if t < 1.8 else MIEDO, 230, 1690, 0.55)
    if t > 1.8:
        cartel(d, 540, Y + 140, "Qué raro…", GRIS)
    return flash(img, i)


def escena4(i):  # pista 3: cámara de seguridad
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    texto(img, "La cámara…", Y, tam=70)
    d.rounded_rectangle([130, 560, 950, 1180], 30, fill=(30, 50, 40), outline=NEGRO, width=12)
    sx = 860 - 600 * min(1, t / 2.0)  # la sombra cruza la pantalla
    pegar(img, SOMBRA, sx, 1140, 0.45)
    d = ImageDraw.Draw(img)
    for k in range(560, 1180, 12):  # rayas de vídeo antiguo
        d.line([140, k, 940, k], fill=(45, 70, 58), width=2)
    d.text((180, 600), "REC", font=fuente(44), fill=P.ROJO)
    if int(t * 3) % 2:
        d.ellipse([290, 605, 325, 640], fill=P.ROJO)
    pegar(img, MIEDO, 300, 1720, 0.5)
    if t > 1.6:
        cartel(d, 540, Y + 140, "Pecho ENORME… patas finas", MORADO)
    # recorta lo que sale de la pantalla
    return flash(img, i)


RESPUESTA = 1.0  # segundo de la escena 5 en el que sale la respuesta


def escena5(i):  # respuesta + consejo + pregunta + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    barra(d)
    if t < RESPUESTA:
        texto(img, "El culpable es…", Y, tam=78)
        d.text((540, Y + 200), "?", font=fuente(160), fill=P.AMARILLO, anchor="mm",
               stroke_width=8, stroke_fill=NEGRO)
        pegar(img, ORGULLO, 330, 1690, 0.6)
    else:
        sx = 8 * math.sin(t * 40) if t < RESPUESTA + 0.5 else 0
        cartel(d, 540, Y - 10, "D) ¡ERA PECHUGA!", P.ROJO)
        pegar(img, MIEDO if t < RESPUESTA + 1.6 else FLEX, 330 + sx, 1690, 0.6)
        if t > RESPUESTA + 0.6:
            cartel(d, 540, Y + 110, "«Iba a volver…»", GRIS)
        if t > RESPUESTA + 1.6:
            texto(img, "Recoge tus discos", Y + 230, tam=70, color=P.AMARILLO)
        if t > RESPUESTA + 2.8:
            texto(img, "Etiqueta a uno así", Y + 340, tam=72)
        if t > RESPUESTA + 3.6:  # bucle
            cartel(d, 540, Y + 495, "Mañana: otra barra cargada…", AZUL)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.0), (escena3, 3.0), (escena4, 3.2), (escena5, 5.6)]
DING = 3.0 + 3.0 + 3.0 + 3.2 + RESPUESTA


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
        ESCENAS[4][0](int(0.5 * FPS)).convert("RGB").save("prueba/5a.png")
        ESCENAS[4][0](int(2.0 * FPS)).convert("RGB").save("prueba/5b.png")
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
