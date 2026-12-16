# Vídeo 2026-12-16: "¿Calentar o ir directo?" (SIN voz). Tipo: enseñar. Del calendario.
# Formato «Adivina»: ¿Cuándo levanta MÁS Pechuga? A) En frío / B) Calentando. Respuesta al final.
#   1. Gancho: «Pechuga nunca calienta». ¿Cuándo levanta MÁS? A) Directo, en frío / B) Calentando antes.
#   2. A) En frío: directo a 60 kg, tiritando. Reps: 1… 2… «¡Me tiembla todo!».
#   3. B) Paso 1/2: 5-10 min de cardio suave. El termómetro sube.
#   4. B) Paso 2/2: series ligeras subiendo peso (20 → 40 → 60 kg), pocas reps, sin cansarse.
#   5. Respuesta: ¡B! 8 repeticiones. «Calentar prepara el cuerpo y rindes más».
#      Pregunta: «¿Tú calientas? SÍ / NO». Bucle: «Mañana: Pechuga calienta… 3 horas».
#   python3 video_2026-12-16.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-16.py          -> crea videos/2026-12-16.mp4 (ritmo propio + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, gota, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, mancuerna, manos, ritmo = v29.cartel, v29.flash, v29.mancuerna, v29.manos, v29.ritmo

SALIDA = "videos/2026-12-16.mp4"
Y = 330
AZUL = (40, 120, 220)
HIELO = (150, 210, 255)
VERDE = (60, 160, 70)
GRIS = (110, 110, 120)
NEGRO = (0, 0, 0)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")


def helado(pj):
    """Pechuga teñido de azul (tiene frío)."""
    a = pj.split()[-1]
    azul = Image.blend(pj.convert("RGB"), Image.new("RGB", pj.size, (90, 160, 255)), 0.45).convert("RGBA")
    azul.putalpha(a)
    return azul


FRIO = helado(MIEDO)


def copo(d, x, y, r=30):
    for k in range(3):
        a = math.radians(60 * k)
        d.line([x - r * math.cos(a), y - r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a)],
               fill="white", width=7)


def termometro(d, x, y, nivel):
    """Termómetro: nivel de 0 (frío) a 1 (caliente)."""
    d.rounded_rectangle([x - 35, y - 380, x + 35, y], 35, fill="white", outline=NEGRO, width=8)
    d.ellipse([x - 65, y - 40, x + 65, y + 90], fill=P.ROJO, outline=NEGRO, width=8)
    alto = 30 + 320 * nivel
    d.rounded_rectangle([x - 18, y - alto, x + 18, y + 20], 18, fill=P.ROJO)


def apuesta(d, y):
    cartel(d, 540, y, "A) Directo, en frío", AZUL)
    cartel(d, 540, y + 115, "B) Calentando antes", P.ROJO)


def con_pesas(img, pj, cx, base, s, kg, arriba=False, dy=0):
    """Pechuga con una mancuerna en cada mano."""
    pegar(img, pj, cx, base + dy, s)
    d = ImageDraw.Draw(img)
    for k, (mx, my) in enumerate(manos(cx, base + dy, s, arriba)):
        mancuerna(d, mx, my, kg if k == 0 else "", 1.0, lado=-1)


def escena1(i):  # gancho
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "Pechuga NUNCA calienta", Y - 60, tam=74, color=P.AMARILLO)
    texto(img, "¿Cuándo levanta MÁS?", Y + 140, tam=62)
    if i == 0 or t > 0.6:
        apuesta(d, Y + 330)
    pegar(img, ORGULLO, 540 + 10 * math.sin(t * 6), 1700, 0.6)
    return flash(img, i)


def escena2(i):  # A) en frío
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 40, "A) En frío", AZUL)
    texto(img, "Directo a 60 kg", Y + 60, tam=72)
    for k in range(6):  # copos de nieve cayendo
        copo(d, 140 + k * 160, (700 + k * 137 + t * 260) % 900 + 700)
    tirita = 9 * math.sin(t * 50)
    sube = 0 if t < 0.6 else -60 * abs(math.sin((t - 0.6) * 2.2)) if t < 2.0 else 0
    con_pesas(img, FRIO, 540 + tirita, 1700, 0.6, "60", arriba=True, dy=sube)
    reps = 0 if t < 1.0 else 1 if t < 1.6 else 2
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y + 220, f"Reps: {reps}…", GRIS)
    if t > 2.0:
        cartel(d, 540, Y + 340, "«¡Me tiembla todo!»", AZUL)
    return flash(img, i)


def escena3(i):  # B) paso 1: cardio suave
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 40, "B) Calentando 1/2", P.ROJO)
    texto(img, "5-10 min de cardio suave", Y + 60, tam=66)
    nivel = min(1, t / 2.6)
    termometro(d, 850, 1500, nivel)
    salto = -70 * abs(math.sin(t * 6))  # saltitos suaves
    pegar(img, NORMAL if t < 1.8 else ORGULLO, 420, 1700 + salto, 0.6)
    d = ImageDraw.Draw(img)
    if t > 1.2:
        gota(d, 250, 1050)
    if t > 1.8:
        cartel(d, 540, Y + 270, "El cuerpo se calienta", VERDE)
    return flash(img, i)


def escena4(i):  # B) paso 2: series ligeras
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 40, "B) Calentando 2/2", P.ROJO)
    texto(img, "Series ligeras subiendo peso", Y + 60, tam=66)
    kg = "20" if t < 1.0 else "40" if t < 2.0 else "60"
    fase = (t % 1.0)
    sube = -60 * abs(math.sin(fase * math.pi * 2))
    con_pesas(img, ORGULLO, 540, 1700, 0.6, kg, arriba=True, dy=sube)
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y + 270, "Pocas reps, sin cansarte", GRIS)
    return flash(img, i)


RESPUESTA = 1.2  # segundo de la escena 5 en el que sale la respuesta


def escena5(i):  # respuesta + consejo + pregunta + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < RESPUESTA:
        texto(img, "Y ahora, 60 kg…", Y, tam=78)
        d.text((540, Y + 220), "?", font=fuente(160), fill=P.AMARILLO, anchor="mm",
               stroke_width=8, stroke_fill=NEGRO)
        con_pesas(img, ORGULLO, 540, 1700, 0.6, "60", arriba=False)
    else:
        sube = -50 * abs(math.sin((t - RESPUESTA) * 6)) if t < RESPUESTA + 1.5 else 0
        con_pesas(img, FLEX, 540, 1700, 0.6, "60", arriba=True, dy=sube)
        d = ImageDraw.Draw(img)
        cartel(d, 540, Y - 30, "¡B! 8 repeticiones", VERDE)
        if t > RESPUESTA + 0.7:
            texto(img, "Calentar prepara el cuerpo y rindes MÁS", Y + 70, tam=60, color=P.AMARILLO)
        if t > RESPUESTA + 2.0:
            texto(img, "¿Tú calientas? SÍ / NO", Y + 260, tam=68)
        if t > RESPUESTA + 3.0:  # bucle / remate
            cartel(d, 540, Y + 430, "Mañana: calienta… 3 horas", AZUL)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.2), (escena3, 3.0), (escena4, 3.0), (escena5, 5.8)]
DING = 3.0 + 3.2 + 3.0 + 3.0 + RESPUESTA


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
