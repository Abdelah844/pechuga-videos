# Vídeo 2026-12-28: "Pechuga en enero vs. en febrero" (SIN voz: solo 22 créditos de vidIQ). Tipo: situación.
# Del calendario: fila del 27 dic («Propósitos de año nuevo»), fecha especial (Año Nuevo) antes del próximo
# vídeo (miércoles 30).
# Formato «Adivina»: «¿Cuánto aguanta Pechuga?» A) Todo el año / B) 1 mes / C) 3 días.
#   1. Gancho: «Enero: "¡Este año SÍ!"». Pechuga sacando músculo junto al calendario de ENERO. Apuesta.
#   2. Días 1, 2 y 3: «¡3 HORAS cada día!». Se marcan los días en el calendario («pum» en cada uno).
#   3. Día 4: no se puede ni mover, tiembla. «Me duele hasta la cresta». Día 4 con una X roja.
#   4. Febrero: en el sofá con el mando. «El lunes empiezo». Consejo correcto:
#      «El truco: 2-3 días a la semana» + «Poco, pero SIEMPRE» (empezar poco a poco y ser constante).
#   5. Respuesta: C) ¡3 DÍAS! + ding. Pregunta: «¿Cuánto aguantas tú?». Bucle: el calendario pasa a
#      MARZO: «¡Este mes SÍ!».
#   Fuentes del consejo: xataka.com (por qué se deja el gym al mes) y vitonica.com (empezar poco a poco).
#   python3 video_2026-12-28.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-28.py          -> crea videos/2026-12-28.mp4 (ritmo propio a 0,5 + «pum» + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")
cartel, flash, mancuerna = v29.cartel, v29.flash, v29.mancuerna
ritmo = import_module("video_2026-11-27b").ritmo

SALIDA = "videos/2026-12-28.mp4"
VOL_RITMO = 0.5
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
MORADO = (140, 70, 190)
GRIS = (110, 110, 120)
BASE = 1650

FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
ORGULLO = P.dibujar(cara="orgulloso")
MIEDO = P.dibujar(cara="miedo")
NORMAL = P.dibujar()


def calendario(d, mes, marcas=(), cruces=(), x0=600, y0=880, color=P.ROJO):
    """Calendario de pared con 3 filas de 4 días. marcas = días con ✔, cruces = días con X."""
    w, h = 360, 380
    d.rectangle([x0, y0, x0 + w, y0 + h], fill="white", outline=(0, 0, 0), width=8)
    d.rectangle([x0, y0, x0 + w, y0 + 80], fill=color, outline=(0, 0, 0), width=8)
    d.text((x0 + w / 2, y0 + 42), mes, font=fuente(50), fill="white", anchor="mm",
           stroke_width=3, stroke_fill=(0, 0, 0))
    for n in range(12):
        cx = x0 + 50 + (n % 4) * 87
        cy = y0 + 135 + (n // 4) * 95
        d.text((cx, cy), str(n + 1), font=fuente(36), fill=(60, 60, 60), anchor="mm")
        if n + 1 in marcas:
            d.line([cx - 28, cy, cx - 6, cy + 24, cx + 32, cy - 26], fill=VERDE, width=12, joint="curve")
        if n + 1 in cruces:
            d.line([cx - 28, cy - 28, cx + 28, cy + 28], fill=P.ROJO, width=11)
            d.line([cx - 28, cy + 28, cx + 28, cy - 28], fill=P.ROJO, width=11)


def apuesta(d, y):
    cartel(d, 480, y, "A) Todo el año", AZUL)
    cartel(d, 480, y + 115, "B) 1 mes", VERDE)
    cartel(d, 480, y + 230, "C) 3 días", MORADO)


def sofa(d):
    d.rounded_rectangle([60, 1250, 900, 1560], 50, fill=(120, 60, 60), outline=(0, 0, 0), width=8)
    d.rounded_rectangle([60, 1050, 900, 1300], 50, fill=(140, 70, 70), outline=(0, 0, 0), width=8)
    for x in (40, 840):
        d.rounded_rectangle([x, 1150, x + 100, 1560], 40, fill=(110, 55, 55), outline=(0, 0, 0), width=8)


def mando(d, x, y):
    d.rounded_rectangle([x - 30, y - 75, x + 30, y + 75], 15, fill=(40, 40, 46), outline=(0, 0, 0), width=5)
    for k in range(3):
        d.ellipse([x - 12, y - 50 + k * 35, x + 12, y - 26 + k * 35], fill=P.ROJO if k == 0 else (150, 150, 160))


# ---------- escenas ----------
def escena1(i):  # gancho
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    calendario(d, "ENERO")
    bob = 10 * abs(math.sin(t * 6))
    pegar(img, FLEX, 330, BASE - bob, 0.8)
    texto(img, "Enero: «¡Este año SÍ!»", Y - 110, tam=58, color=P.AMARILLO)
    if t > 1.0:
        texto(img, "¿Cuánto aguanta Pechuga?", Y - 5, tam=58)
        apuesta(d, Y + 200)
    return flash(img, i)


MARCAS2 = (0.5, 1.4, 2.3)  # segundos de la escena 2 en que se marca cada día


def escena2(i):  # días 1, 2 y 3: 3 horas cada día
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    hechos = sum(1 for m in MARCAS2 if t >= m)
    calendario(d, "ENERO", marcas=range(1, hechos + 1))
    arriba = math.sin(t * 7) > 0
    pegar(img, P.dibujar(cara="orgulloso", brazos="arriba") if arriba else ORGULLO, 330, BASE, 0.8)
    if arriba:
        mancuerna(d, 110, 1080, "", 1.0)
        mancuerna(d, 540, 1080, "", 1.0)
    else:
        mancuerna(d, 140, 1300, "", 1.0)
        mancuerna(d, 520, 1300, "", 1.0)
    texto(img, f"Día {max(1, hechos)}:", Y - 110, tam=80, color=P.AMARILLO)
    cartel(d, 540, Y + 60, "¡3 HORAS cada día!", P.ROJO)
    if hechos == 3:
        texto(img, "«Soy imparable»", Y + 150, tam=60)
    return flash(img, i)


def escena3(i):  # día 4: no se puede mover
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    calendario(d, "ENERO", marcas=(1, 2, 3), cruces=(4,) if t > CRUZ3 else ())
    sx = 9 * math.sin(t * 60)  # tiembla
    pegar(img, MIEDO, 330 + sx, BASE, 0.8)
    for k in range(3):  # rayitas de dolor
        a = -2.2 + k * 0.6
        d.line([330 + 330 * math.cos(a), 1050 + 330 * math.sin(a),
                330 + 410 * math.cos(a), 1050 + 410 * math.sin(a)], fill=P.AMARILLO, width=10)
    texto(img, "Día 4:", Y - 110, tam=80, color=P.AMARILLO)
    texto(img, "«Me duele hasta la cresta»", Y - 5, tam=60)
    return flash(img, i)


CONSEJO4 = 1.4


def escena4(i):  # febrero: en el sofá + consejo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sofa(d)
    pegar(img, NORMAL if int(t * 2) % 4 else ORGULLO, 420, 1500, 0.72)
    mando(d, 700, 1250)
    for k in range(3):  # «zzz»
        d.text((620 + k * 45, 980 - k * 60 - (t * 30) % 40), "z", font=fuente(60 + k * 12),
               fill="white", anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    texto(img, "Febrero:", Y - 120, tam=80, color=P.AMARILLO)
    texto(img, "«El lunes empiezo»", Y - 15, tam=62)
    if t > CONSEJO4:
        cartel(d, 540, Y + 130, "El truco: 2-3 días a la semana", VERDE)
        cartel(d, 540, Y + 245, "Poco, pero SIEMPRE", VERDE)
    return flash(img, i)


BUCLE5 = 3.2
PERO5 = 1.0
PREG5 = 0.8
CRUZ3 = 1.2


def escena5(i):  # respuesta + pregunta + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < BUCLE5:
        calendario(d, "ENERO", marcas=(1, 2, 3), cruces=range(4, 13))
        pegar(img, MIEDO if t < PERO5 else ORGULLO, 330, BASE, 0.8)
        texto(img, "C) ¡3 DÍAS!", Y - 130, tam=96, color=P.AMARILLO)
        texto(img, "«Pero fueron intensos»" if t > PERO5 else "«¡¿QUÉ?!»", Y - 15, tam=56)
    else:  # bucle: llega marzo
        calendario(d, "MARZO", color=AZUL)
        pegar(img, FLEX, 330, BASE - 10 * abs(math.sin(t * 6)), 0.8)
        texto(img, "Marzo: «¡Este mes SÍ!»", Y - 110, tam=58, color=P.AMARILLO)
    if t > PREG5:
        cartel(d, 540, Y + 150, "¿Cuánto aguantas tú?", VERDE)
        cartel(d, 540, Y + 265, "¿A, B o C?", MORADO)
    return flash(img, i)


ESCENAS = [(escena1, 3.4), (escena2, 3.4), (escena3, 3.2), (escena4, 3.8), (escena5, 4.6)]


def audio(total, ruta):
    """Ritmo propio + «pum» en cada día marcado + «ding» en la respuesta (todo hecho con ffmpeg)."""
    ritmo(total, "tmp_ritmo.wav")
    ding = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    pum = "0.9*sin(2*PI*(55+120*exp(-t*25))*t)*exp(-t*9)"
    ini = [sum(dur for _, dur in ESCENAS[:k]) for k in range(len(ESCENAS))]
    golpes = [ini[1] + m for m in MARCAS2] + [ini[2] + CRUZ3]
    md = int(ini[4] * 1000)
    ent = ["-i", "tmp_ritmo.wav", "-f", "lavfi", "-t", "0.8", "-i", f"aevalsrc={ding}:s=44100"]
    filtro = f"[0:a]volume={VOL_RITMO}[r];[1:a]adelay={md}|{md},volume=0.8,apad[b];"
    etiquetas = "[r][b]"
    for k, g in enumerate(golpes):
        ent += ["-f", "lavfi", "-t", "0.6", "-i", f"aevalsrc={pum}:s=44100"]
        ms = int(g * 1000)
        filtro += f"[{k + 2}:a]adelay={ms}|{ms},volume=0.9,apad[p{k}];"
        etiquetas += f"[p{k}]"
    filtro += f"{etiquetas}amix=inputs={len(golpes) + 2}:duration=first:normalize=0,alimiter=limit=0.95[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ent, "-filter_complex", filtro,
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.9)).convert("RGB").save(f"prueba/{n + 1}.png")
        escena1(0).convert("RGB").save("prueba/portada.png")
        escena2(int(1.0 * FPS)).convert("RGB").save("prueba/2a.png")
        escena5(int(2.0 * FPS)).convert("RGB").save("prueba/5a.png")
        sys.exit()
    VOZ = None
    if len(sys.argv) > 1 and sys.argv[1] == "voz":
        # Versión CON voz: audio/2026-12-28.mp3 (ElevenLabs «Antonio», hecha GRATIS por el dueño),
        # acelerada a 1,25x. Cada escena dura lo que su frase (cortes en las pausas de la voz).
        SALIDA, VOZ, VOL_RITMO = "videos/2026-12-28b.mp4", "audio/2026-12-28.mp3", 0.2
        cortes = [0, 5.95, 11.50, 14.62, 21.17, 27.95]  # segundos en el audio original
        dur = [(cortes[k + 1] - cortes[k]) / 1.25 for k in range(5)]
        dur[-1] += 0.3
        ESCENAS = [(f, d) for (f, _), d in zip(ESCENAS, dur)]
        MARCAS2 = (0.4, 0.9, 1.5)
        CRUZ3 = 0.6
        CONSEJO4 = 1.9
        PERO5, PREG5, BUCLE5 = 1.6, 2.8, 4.5
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    audio(total, "tmp_audio.wav")
    if VOZ:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_audio.wav", "-i", VOZ,
                        "-filter_complex", "[1:a]atempo=1.25,aresample=44100,volume=1.0[v];"
                        "[0:a][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                        "-map", "[a]", "-ac", "2", "tmp_audio2.wav"], check=True)
        os.replace("tmp_audio2.wav", "tmp_audio.wav")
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
