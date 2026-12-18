# Vídeo 2026-12-18: "¿Cardio o pesas? El resultado" (SIN voz). Tipo: participación (resultado) + enseñar.
# No se pudieron leer los votos del 17 dic (vidIQ: 1 crédito, leer comentarios cuesta 5),
# así que NO decimos que ganó por votos: Pechuga «no sabe contar votos» y tira una moneda.
#   1. Gancho: «El resultado…» Pechuga tira una moneda: A) CARDIO / B) PESAS. ¿Qué sale?
#   2. Sale A = CARDIO. Pechuga feliz: «¡Me libré de PIERNA!»
#   3. Cinta, minuto 1: suda y le tiemblan las patas: «¿Por qué me arden las patas?»
#   4. Giro: «CORRER = PIERNA» «¡¿QUÉ?!» (+ ding)
#   5. Consejo correcto (OMS): no hace falta elegir, haz las DOS: unos 150 min de cardio
#      moderado a la semana + fuerza 2 días. Pregunta: «¿Tú haces las dos? SÍ / NO».
#      Bucle: vuelve a girar la moneda.
#   python3 video_2026-12-18.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-18.py          -> crea videos/2026-12-18.mp4 (ritmo propio + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, gota, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo
v17 = import_module("video_2026-12-17")
cinta, lineas_velocidad, espejo = v17.cinta, v17.lineas_velocidad, v17.espejo

SALIDA = "videos/2026-12-18.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
NEGRO = (0, 0, 0)
ORO = (240, 190, 40)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")


def moneda(d, x, y, t, letra="?", gira=True):
    """Moneda dorada; si gira, se estrecha y se ensancha."""
    ancho = abs(math.cos(t * 12)) if gira else 1.0
    rx, ry = max(8, 110 * ancho), 110
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=ORO, outline=(150, 110, 10), width=8)
    if ancho > 0.5:
        d.text((x, y), letra, font=fuente(int(110 * ancho)), fill=(150, 110, 10), anchor="mm")


def ab(d, y):
    cartel(d, 270, y, "A) CARDIO", AZUL)
    cartel(d, 810, y, "B) PESAS", P.ROJO)


def escena1(i):  # gancho
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "¿Cardio o pesas?", Y - 90, tam=66)
    texto(img, "EL RESULTADO", Y - 5, tam=84, color=P.AMARILLO)
    ab(d, Y + 140)
    texto(img, "Pechuga no sabe contar votos…", Y + 260, tam=48)
    if t > 1.2:
        texto(img, "¡Tira una MONEDA!", Y + 340, tam=64, color=P.AMARILLO)
    alto = 0 if t < 1.2 else 260 * math.sin(min(1, (t - 1.2) / 1.8) * math.pi)
    moneda(d, 540, 1000 - alto, t, "?", gira=t > 1.2)
    pegar(img, NORMAL if int(t * 2) % 2 == 0 else espejo(NORMAL), 540, 1700, 0.6)
    return flash(img, i)


def escena2(i):  # sale A
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 30, "Ha salido… A) CARDIO", AZUL)
    moneda(d, 540, 860, t, "A", gira=False)
    if t > 0.9:
        texto(img, "«¡Me libré de PIERNA!»", Y + 120, tam=72, color=P.AMARILLO)
        salto = -60 * abs(math.sin(t * 8))
        pegar(img, FLEX, 540, 1700 + salto, 0.6)
    else:
        pegar(img, MIEDO, 540, 1700, 0.6)
    return flash(img, i)


def escena3(i):  # cinta, minuto 1
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 30, "Minuto 1…", AZUL)
    cinta(d, t)
    lineas_velocidad(d, t)
    bote = -40 * abs(math.sin(t * 14))
    tiembla = 10 * math.sin(t * 50) if t > 1.0 else 0
    pegar(img, NORMAL if t < 1.0 else MIEDO, 520 + tiembla, 1720 + bote, 0.6)
    d = ImageDraw.Draw(img)
    if t > 1.0:
        gota(d, 300, 1080)
        gota(d, 760, 1020)
        gota(d, 250, 1300)
        texto(img, "«¿Por qué me arden las patas?»", Y + 90, tam=66, color=P.AMARILLO)
    return flash(img, i)


DING = 3.0 + 3.0 + 3.4 + 0.4


def escena4(i):  # giro
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t > 0.4:
        tam = int(min(1, (t - 0.4) / 0.25) * 80) + 10
        d.text((540, Y + 40), "CORRER = PIERNA", font=fuente(tam), fill=P.ROJO, anchor="mm",
               stroke_width=8, stroke_fill="white")
    if t > 1.2:
        texto(img, "«¡¿QUÉ?!»", Y + 220, tam=90, color=P.AMARILLO)
    tiembla = 14 * math.sin(t * 60) if t > 0.4 else 0
    pegar(img, MIEDO, 540 + tiembla, 1700, 0.62)
    d = ImageDraw.Draw(img)
    gota(d, 330, 1200)
    gota(d, 760, 1150)
    return flash(img, i)


def escena5(i):  # consejo + pregunta + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "No elijas: ¡haz las DOS!", Y - 80, tam=66, color=P.AMARILLO)
    texto(img, "Cardio: unos 150 min/semana", Y + 30, tam=50)
    texto(img, "+ Fuerza: 2 días/semana", Y + 100, tam=50)
    texto(img, "(lo recomienda la OMS)", Y + 165, tam=38, color=(200, 200, 210))
    if t > 1.6:
        cartel(d, 540, Y + 290, "¿Tú haces las dos? SÍ / NO", VERDE)
    if t > 3.4:  # bucle: vuelve a tirar la moneda
        moneda(d, 540, 960 - 120 * math.sin((t - 3.4) * 3), t, "?", gira=True)
    pegar(img, ORGULLO, 540, 1700, 0.6)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.0), (escena3, 3.4), (escena4, 2.8), (escena5, 4.6)]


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
