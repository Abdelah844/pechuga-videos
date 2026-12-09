# Vídeo 2026-12-09: "¿Cuántas series necesitas? Pechuga te lo dice" (CON voz). Tipo: enseñar. Del calendario.
# Voz: ElevenLabs «Antonio», generada GRATIS por el dueño (audio/2026-12-09.mp3, 27,5 s),
# acelerada a 1,25x (mismo tono) -> ~22 s. Cada escena dura lo que su frase.
# Gancho: «Pechuga hacía 40 series de bíceps» + apuesta: A) 40 al día / B) 20 al día / C) 10 a la semana.
# Consejo correcto: más series no es más músculo; el músculo crece al descansar.
# Para empezar, unas 10 series por músculo A LA SEMANA, repartidas en 2 días. Respuesta (C) al final.
# Bucle: al acabar, Pechuga coge otra vez las mancuernas («¿Y si hago 41?»).
#   python3 video_2026-12-09.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-09.py          -> crea videos/2026-12-09.mp4 (voz + ritmo bajito)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
v30 = import_module("video_2026-11-30")  # móvil
cartel, flash, ritmo, mancuerna, manos = v29.cartel, v29.flash, v29.ritmo, v29.mancuerna, v29.manos
movil = v30.movil

SALIDA = "videos/2026-12-09.mp4"
AUDIO = "audio/2026-12-09.mp3"
VEL = 1.25  # aceleración de la voz
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (210, 210, 220)
CX, BASE, S = 500, 1650, 0.78

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
MIEDO_ARRIBA = P.dibujar(cara="miedo", brazos="arriba")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")


def curl(img, d, arriba, pj_arriba, pj_abajo, kg="", color=P.ROJO, dx=0.0, dy=0.0):
    """Pechuga haciendo curl de bíceps con dos mancuernas."""
    pegar(img, pj_arriba if arriba else pj_abajo, CX + dx, BASE + dy, S)
    for k, (x, y) in enumerate(manos(CX + dx, BASE + dy, S, arriba)):
        mancuerna(d, x, y, kg if k == 0 else "", 0.9, color=color)


def apuesta(d, aparecen=3):
    opciones = [("A) 40 al día", AZUL), ("B) 20 al día", VERDE), ("C) 10 a la semana", P.ROJO)]
    for n, (frase, color) in enumerate(opciones[:aparecen]):
        cartel(d, 480, 650 + n * 115, frase, color)


def escena1(i):  # gancho: 40 series de bíceps, el contador vuela. ¿Cuántas necesitas? A / B / C
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    arriba = (t * 4) % 1 < 0.5
    curl(img, d, arriba, FLEX, ORGULLO)
    serie = min(38, 1 + int(t * 11))
    texto(img, "Pechuga hacía 40 series de bíceps", Y - 10, tam=62, color=P.AMARILLO)
    cartel(d, 480, Y + 185, f"SERIE {serie}/40", (90, 90, 100))
    if i == 0:  # portada: título + pregunta + opciones
        apuesta(d)
    else:
        apuesta(d, aparecen=min(3, int(t / 0.5) + 1))
    return flash(img, i)


def escena2(i):  # serie 39… ya no puede ni con el móvil: se le cae
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    tiembla = 7 * math.sin(t * 45)
    pegar(img, MIEDO, CX + tiembla, BASE, S)
    cartel(d, 480, Y + 40, "SERIE 39/40", P.ROJO)
    if t > 2.2:
        texto(img, "Ya no levanta ni el móvil", Y + 130, tam=60)
    mx, my = manos(CX, BASE, S, False)[1]
    caida = 0 if t < 2.6 else min(1, (t - 2.6) / 0.5)
    movil(d, mx + 20, my - 40 + caida * (1470 - my), 1.0)
    if t > 3.1:
        cartel(d, mx - 40, 1300, "¡PLOF!", AZUL)
    for k in range(3):
        gota(d, CX - 120 + k * 120, 1000 + ((t * 300 + k * 90) % 300))
    return flash(img, i)


def escena3(i):  # al día siguiente se mira el bíceps… IGUAL. Más series no es más músculo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, FLEX if t < 2.4 else MIEDO_ARRIBA, CX, BASE, S)
    texto(img, "Al día siguiente…", Y - 10, tam=70, color=P.AMARILLO)
    if t > 2.4:
        cartel(d, 480, Y + 170, "Bíceps: IGUAL", (90, 90, 100))
    if t > 3.0:
        z = 1 + 0.2 * math.exp(-(t - 3.0) * 8)
        d.text((480, Y + 330), "Más series", font=fuente(int(78 * z)), fill="white", anchor="mm",
               stroke_width=8, stroke_fill=(0, 0, 0))
        d.text((480, Y + 430), "NO es más músculo", font=fuente(int(70 * z)), fill=P.ROJO,
               anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    return flash(img, i)


def escena4(i):  # pero entonces… Pechuga duerme: el músculo crece cuando DESCANSAS
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    d.rectangle([150, 1380, 860, 1430], fill=(70, 70, 80), outline=(0, 0, 0), width=6)  # banco
    for x in (220, 780):
        d.rectangle([x - 15, 1430, x + 15, 1500], fill=(30, 30, 34))
    dormido = ORGULLO.rotate(90, expand=True)  # tumbado, con los ojos cerrados
    respira = 6 * math.sin(t * 3)
    pegar(img, dormido, 480, 1445 + respira, 0.62)
    for k in range(3):  # Zzz que suben
        fase = (t * 0.8 + k * 0.33) % 1
        d.text((330 - k * 30 - fase * 60, 1000 - fase * 260), "Z", font=fuente(60 + k * 16),
               fill=(200, 220, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    texto(img, "El músculo crece", Y - 10, tam=78)
    texto(img, "cuando DESCANSAS", Y + 85, tam=78, color=(110, 210, 120))
    if t > 1.2:
        cartel(d, 480, Y + 260, "No cuando haces 40 series", (90, 90, 100))
    return flash(img, i)


DIAS = ["L", "M", "X", "J", "V", "S", "D"]


def semana(d, y, t):
    """Semana con 5 series el lunes y 5 el jueves."""
    for n, dia in enumerate(DIAS):
        x = 140 + n * 115
        activo = dia in ("L", "J")
        color = VERDE if activo else (70, 70, 80)
        d.rounded_rectangle([x - 50, y - 60, x + 50, y + 60], 18, fill=color, outline=(0, 0, 0), width=6)
        d.text((x, y - 25), dia, font=fuente(44), fill="white", anchor="mm", stroke_width=4,
               stroke_fill=(0, 0, 0))
        if activo and t > 3.4:
            d.text((x, y + 28), "5", font=fuente(48), fill=P.AMARILLO, anchor="mm", stroke_width=5,
                   stroke_fill=(0, 0, 0))


def escena5(i):  # respuesta C + pregunta encima. Bucle: «¿Y si hago 41?»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    final = t > 5.6
    arriba = (t * 2) % 1 < 0.5 and not final
    curl(img, d, arriba, FLEX, ORGULLO, kg="10 kg", color=VERDE)
    cartel(d, 480, Y + 20, "Respuesta: C", P.ROJO)
    if t > 1.3:
        texto(img, "Para empezar: unas 10 series por músculo A LA SEMANA", Y + 100, tam=54)
    semana(d, Y + 370, t)
    if t > 4.4:
        texto(img, "¿Cuántas haces tú?", Y + 465, tam=72, color=P.AMARILLO)
    if final:
        cartel(d, 480, 935, "Pechuga: «¿Y si hago 41?»", AZUL)
    return flash(img, i)


# Cortes en las pausas de la voz (segundos ya a 1,25x). Fin de la voz: 21,8 s.
CORTES = [0, 4.8, 8.6, 13.3, 15.85, 22.3]
FUNCIONES = [escena1, escena2, escena3, escena4, escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.85)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        ESCENAS[1][0](int(0.6 * FPS)).convert("RGB").save("prueba/2a.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = CORTES[-1]
    ritmo(total, "tmp_ritmo.wav")
    # voz acelerada (mismo tono) + ritmo bajito de fondo
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", AUDIO, "-i", "tmp_ritmo.wav", "-filter_complex",
                    f"[0:a]atempo={VEL},volume=1.6,apad[v];[1:a]volume=0.18[r];"
                    "[v][r]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-t", str(total), "tmp_mezcla.wav"], check=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_mezcla.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    for k, (fn, dur) in enumerate(ESCENAS):
        frames = int(round(CORTES[k + 1] * FPS)) - int(round(CORTES[k] * FPS))
        for i in range(frames):
            p.stdin.write(fn(i).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    for f in ("tmp_ritmo.wav", "tmp_mezcla.wav"):
        os.remove(f)
    print("hecho:", SALIDA)
