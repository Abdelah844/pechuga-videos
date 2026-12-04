# Vídeo 2026-12-05: "Hipertrofia vs. fuerza: ¿qué entrenas tú?" (CON voz). Tipo: enseñar.
# Voz: ElevenLabs "Antonio" (español de España), generada por el dueño -> audio/2026-12-05.mp3
# El audio dura 24,8 s; se acelera a 1,25x (atempo, mismo tono) para quedar en ~20 s.
# Consejo correcto: fuerza = mucho peso y pocas repeticiones (1-5);
#                  músculo = algo menos de peso, más repeticiones (8-12) cerca del fallo.
#   python3 video_2026-12-05.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-05.py          -> crea videos/2026-12-05.mp4 (voz + ritmo bajito)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, ritmo, mancuerna, manos = v29.cartel, v29.flash, v29.ritmo, v29.mancuerna, v29.manos
barra = import_module("video_2026-12-02").barra

SALIDA = "videos/2026-12-05.mp4"
AUDIO = "audio/2026-12-05.mp3"
VEL = 1.25  # aceleración de la voz
Y = 330
AZUL = (40, 120, 220)
GRIS = (200, 200, 210)
CX, BASE, S = W / 2 - 60, 1660, 0.95

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
MIEDO_ARRIBA = P.dibujar(cara="miedo", brazos="arriba")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")


def contador(d, n, color, y=760):
    cartel(d, CX, y, f"REPETICIÓN {n}", color)


def escena1(i):  # ¿Quieres músculo o fuerza? Pechuga quiere las dos… y no sabe cuál es cuál.
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < 2.1:
        pj = NORMAL
    elif t < 3.3:
        pj = FLEX
    else:
        pj = MIEDO
    pegar(img, pj, CX + (6 * math.sin(t * 40) if t > 3.3 else 0), BASE, S)
    texto(img, "¿Quieres músculo o fuerza?", Y, tam=84, color=P.AMARILLO)
    cambia = t > 3.3 and int(t * 4) % 2 == 0  # los carteles se cambian de sitio: no sabe cuál es cuál
    xa, xb = (740, 280) if cambia else (280, 740)
    cartel(d, xa, 640, "MÚSCULO", AZUL)
    cartel(d, xb, 640, "FUERZA", P.ROJO)
    if t > 2.1:
        texto(img, "Pechuga quiere las dos…", 750, tam=60)
    if t > 3.3:
        texto(img, "y no sabe cuál es cuál", 840, tam=60, color=GRIS)
    return flash(img, i)


def escena2(i):  # Fuerza: mucho peso y pocas repeticiones, de una a cinco.
    t = i / FPS
    img = FONDO.copy().convert("RGBA")
    d = ImageDraw.Draw(img)
    rep = min(5, 1 + int(max(0, t - 0.9) / 0.55))
    arriba = int(t / 0.55) % 2 == 0
    temblor = 8 * math.sin(t * 35)
    yb = BASE - 632 + (0 if arriba else 120)
    barra(d, CX + temblor, yb, discos=4, dobla=45)  # mucho peso: la barra se dobla
    pegar(img, MIEDO_ARRIBA, CX + temblor, BASE, S)
    texto(img, "FUERZA:", Y - 20, tam=100, color=P.ROJO)
    if t > 0.9:
        texto(img, "mucho peso y pocas repeticiones (1 a 5)", 460, tam=60)
        contador(d, rep, P.ROJO, 690)
    return flash(img.convert("RGB"), i)


def escena3(i):  # Músculo: algo menos de peso y más repeticiones, de 8 a 12, casi hasta no poder más.
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    rep = min(12, 1 + int(max(0, t - 0.9) / 0.32))
    arriba = int(t / 0.32) % 2 == 0
    cansado = t > 3.6
    pj = (MIEDO_ARRIBA if arriba else MIEDO) if cansado else (FLEX if arriba else ORGULLO)
    pegar(img, pj, CX, BASE, S)
    for k, (x, y) in enumerate(manos(CX, BASE, S, arriba)):
        mancuerna(d, x, y, "12 kg" if k == 0 else "", 0.9, color=AZUL)
    texto(img, "MÚSCULO:", Y - 20, tam=100, color=(110, 170, 255))
    if t > 0.9:
        texto(img, "algo menos de peso y más repeticiones (8 a 12)", 460, tam=60)
        contador(d, rep, AZUL, 690)
    if cansado:
        texto(img, "casi hasta no poder más", 790, tam=60, color=P.AMARILLO)
        for k, (x, y) in enumerate([(220, 1000), (720, 960)]):
            gota(d, x, y + ((t * 260) + k * 150) % 260)
    return flash(img, i)


def escena4(i):  # Pechuga hace 50 repeticiones con la barra vacía… y lo llama fuerza.
    t = i / FPS
    img = FONDO.copy().convert("RGBA")
    d = ImageDraw.Draw(img)
    rep = min(50, 1 + int(t * 22))
    arriba = int(t * 12) % 2 == 0
    barra(d, CX, BASE - 632 + (0 if arriba else 90), discos=0)
    pegar(img, FLEX, CX, BASE, S)
    texto(img, "Pechuga: 50 repeticiones con la barra vacía", Y, tam=72, color=P.AMARILLO)
    contador(d, rep, (90, 90, 100), 680)
    if t > 2.6:
        z = 1 + 0.2 * math.exp(-(t - 2.6) * 8)
        d.text((CX, 820), "«ESTO ES FUERZA»", font=fuente(int(80 * z)), fill="white", anchor="mm",
               stroke_width=9, stroke_fill=P.ROJO)
    return flash(img.convert("RGB"), i)


def escena5(i):  # ¿Y tú? ¿Músculo o fuerza? Dímelo en comentarios.
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, FLEX, 400 + 5 * math.sin(t * 6), BASE, 0.85)
    texto(img, "¿Y tú?", Y, tam=100, color=P.AMARILLO)
    if t > 0.6:
        cartel(d, 300, 560, "MÚSCULO", AZUL)
        cartel(d, 740, 560, "FUERZA", P.ROJO)
    if t > 1.7:
        texto(img, "Dímelo en comentarios", 700, tam=64)
    return flash(img, i)


# Cortes en las pausas de la voz (segundos del audio original / 1,25)
CORTES = [0, 5.87, 10.50, 16.85, 21.36, 24.84]
CORTES = [c / VEL for c in CORTES]
FUNCIONES = [escena1, escena2, escena3, escena4, escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.85)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = CORTES[-1] + 0.3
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
    n_total = int(total * FPS)
    n = 0
    for k, (fn, dur) in enumerate(ESCENAS):
        frames = int(round(CORTES[k + 1] * FPS)) - int(round(CORTES[k] * FPS))
        if k == len(ESCENAS) - 1:
            frames = n_total - n
        for i in range(frames):
            p.stdin.write(fn(i).convert("RGB").tobytes())
            n += 1
    p.stdin.close()
    p.wait()
    for f in ("tmp_ritmo.wav", "tmp_mezcla.wav"):
        os.remove(f)
    print("hecho:", SALIDA)
