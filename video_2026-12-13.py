# Vídeo 2026-12-13: "¿Ectomorfo, mesomorfo o endomorfo? 🤔 Pechuga lo explica" CON voz (ElevenLabs «Antonio», hecha por el dueño, 1,25x). Tipo: participación + enseñar.
# Del calendario (13 dic, pedido por el dueño). Fuentes: fitgeneration.es/tipos-de-cuerpo y vitonica.com (somatotipos).
# Formato «Adivina» + lista con contador: «¿Qué tipo de cuerpo tiene Pechuga?» A) Ecto / B) Meso / C) Endo.
#   1. Gancho: «¿Qué tipo de cuerpo tienes?» + «¿Y Pechuga?» A / B / C.
#   2. 1/3 ECTOMORFO: delgado, le cuesta ganar peso. Pero SÍ puede ganar músculo: entrena, come y duerme.
#   3. 2/3 MESOMORFO: musculoso, gana músculo con facilidad (Pechuga sacando bíceps).
#   4. 3/3 ENDOMORFO: más ancho, guarda grasa con más facilidad (Pechuga con tripita y turrón).
#   5. Giro: casi todos somos una MEZCLA y el cuerpo CAMBIA con entreno y comida.
#      Respuesta: Pechuga es ¡LOS 3! (pecho de meso, patas de ecto, tripa de endo).
#      Pregunta encima: «¿Cuál crees que eres? A, B o C». Bucle: vuelve la pregunta del principio.
#   python3 video_2026-12-13.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-13.py          -> crea videos/2026-12-13.mp4 (voz + ritmo bajito + «ding»)
import math, os, subprocess, sys
from PIL import ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-13.mp4"
AUDIO = "audio/2026-12-13.mp3"
VEL = 1.25  # aceleración de la voz
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
MORADO = (140, 70, 190)
GRIS = (110, 110, 120)
CX, BASE, S = 480, 1650, 0.78


def con_tripa(pj, ancho=150):
    """Pechuga con tripita redonda debajo del pecho."""
    pj = pj.copy()
    d = ImageDraw.Draw(pj)
    d.ellipse([350 - ancho, 560, 350 + ancho, 705], fill=P.CREMA, outline=P.NEGRO, width=7)
    d.ellipse([343, 625, 357, 639], fill=P.NEGRO)  # ombligo
    return pj


ECTO = P.dibujar(pecho=0.6)
ECTO_MIEDO = P.dibujar(pecho=0.6, cara="miedo")
ECTO_FLEX = P.dibujar(pecho=0.6, cara="orgulloso", brazos="arriba")
MESO = P.dibujar(pecho=1.5, cara="orgulloso", brazos="arriba")
MESO2 = P.dibujar(pecho=1.5, cara="orgulloso")
ENDO = con_tripa(P.dibujar(pecho=1.2), 175)
ENDO_MIEDO = con_tripa(P.dibujar(pecho=1.2, cara="miedo"), 175)
MEZCLA = con_tripa(P.dibujar(pecho=1.3, cara="orgulloso"), 150)
MEZCLA_FLEX = con_tripa(P.dibujar(pecho=1.3, cara="orgulloso", brazos="arriba"), 150)
DUDA = P.dibujar(cara="miedo")


def opciones(d, y):
    cartel(d, 480, y, "A) Ectomorfo", AZUL)
    cartel(d, 480, y + 115, "B) Mesomorfo", VERDE)
    cartel(d, 480, y + 230, "C) Endomorfo", MORADO)


def contador(d, n):
    cartel(d, 140, 230, f"{n}/3", GRIS)


def interrogante(d, x, y, t):
    d.text((x, y + 12 * math.sin(t * 6)), "?", font=fuente(150), fill=P.AMARILLO, anchor="mm",
           stroke_width=8, stroke_fill=(0, 0, 0))


def plato(d, x, y, t):
    """Plato con comida (para el ecto que come y no engorda)."""
    d.ellipse([x - 110, y - 30, x + 110, y + 30], fill="white", outline=(0, 0, 0), width=6)
    for k in range(3):
        d.ellipse([x - 70 + k * 50, y - 45, x - 20 + k * 50, y + 5], fill=(200, 120, 60), outline=(0, 0, 0), width=4)


def turron(d, x, y):
    d.rounded_rectangle([x - 90, y - 35, x + 90, y + 35], 10, fill=(230, 200, 140), outline=(0, 0, 0), width=6)
    for k in range(5):
        d.ellipse([x - 70 + k * 32, y - 12, x - 50 + k * 32, y + 8], fill=(150, 100, 50))
    d.text((x, y + 80), "TURRÓN", font=fuente(40), fill="white", anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))


def escena1(i):  # gancho: ¿qué tipo de cuerpo tienes? ¿Y Pechuga? A / B / C
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 5 * math.sin(t * 30)
    pegar(img, DUDA, 480 + sx, BASE, 0.7)
    interrogante(d, 760, 1050, t)
    texto(img, "¿Qué tipo de cuerpo tienes?", Y - 10, tam=74, color=P.AMARILLO)
    if i == 0 or t > 0.7:
        texto(img, "¿Y Pechuga?", Y + 190, tam=66)
        opciones(d, Y + 330)
    return flash(img, i)


def escena2(i):  # 1/3 ectomorfo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 1)
    cartel(d, 480, Y + 20, "A) ECTOMORFO", AZUL)
    if t < 3.5:
        texto(img, "Delgado. Le cuesta ganar peso", Y + 100, tam=60)
        plato(d, 790, 1350, t)
        pegar(img, ECTO_MIEDO if int(t * 3) % 2 else ECTO, CX - 60, BASE, S)
        if t > 1.6:
            cartel(d, 790, 1180, "Come… y nada", GRIS)
    else:
        texto(img, "¿Puede ganar músculo?", Y + 100, tam=62)
        cartel(d, 480, Y + 260, "¡SÍ! Entrena, come y duerme", VERDE)
        bob = 10 * abs(math.sin(t * 6))
        pegar(img, ECTO_FLEX, CX, BASE - bob, S)
    return flash(img, i)


def escena3(i):  # 2/3 mesomorfo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 2)
    cartel(d, 480, Y + 20, "B) MESOMORFO", VERDE)
    texto(img, "Musculoso. Gana músculo con más facilidad", Y + 100, tam=62)
    z = min(1.0, 0.7 + t * 0.6)
    pegar(img, MESO if int(t * 3) % 2 == 0 else MESO2, CX, BASE, S * z)
    for k in range(8):  # destellos
        a = k * math.pi / 4 + t * 1.5
        r = 430 + 25 * math.sin(t * 6 + k)
        x, y = CX + r * math.cos(a), 1180 + 0.8 * r * math.sin(a)
        d.regular_polygon((x, y, 20), 4, rotation=45, fill=P.AMARILLO)
    return flash(img, i)


def escena4(i):  # 3/3 endomorfo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    cartel(d, 480, Y + 20, "C) ENDOMORFO", MORADO)
    texto(img, "Más ancho. Guarda grasa con más facilidad", Y + 100, tam=62)
    turron(d, 790, 1300)
    pegar(img, ENDO_MIEDO if t > 3.2 else ENDO, CX - 60, BASE, S)
    if t > 3.2:
        cartel(d, 480, Y + 330, "«Es diciembre, no cuenta»", GRIS)
    return flash(img, i)


GIRO = 4.9  # segundo de la escena 5 en el que sale la respuesta


def escena5(i):  # giro + respuesta + pregunta encima. Bucle con la pregunta del principio
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < GIRO:
        texto(img, "Pero ojo:", Y - 10, tam=74, color=P.AMARILLO)
        cartel(d, 480, Y + 130, "Casi todos somos", AZUL)
        cartel(d, 480, Y + 245, "una MEZCLA", AZUL)
        if t > 2.4:
            cartel(d, 480, Y + 360, "y el cuerpo CAMBIA", VERDE)
            cartel(d, 480, Y + 475, "con entreno y comida", VERDE)
        pegar(img, DUDA, CX, BASE, S)
        return flash(img, i)
    texto(img, "¿Y Pechuga?", Y - 10, tam=74)
    cartel(d, 480, Y + 130, "¡LOS 3!", P.ROJO)
    pegar(img, MEZCLA_FLEX if int(t * 3) % 2 else MEZCLA, 290, BASE, 0.7)
    # etiquetas con flecha a cada parte (sin pasar de x = 940: a la derecha están los botones de TikTok)
    if t > GIRO + 0.3:
        d.line([450, 1260, 520, 1150], fill=P.AMARILLO, width=12)
        cartel(d, 720, 1110, "Pecho: MESO", VERDE)
    if t > GIRO + 0.7:
        d.line([420, 1390, 520, 1360], fill=P.AMARILLO, width=12)
        cartel(d, 720, 1340, "Tripa: ENDO", MORADO)
    if t > GIRO + 1.1:
        d.line([320, 1580, 520, 1560], fill=P.AMARILLO, width=12)
        cartel(d, 720, 1560, "Patas: ECTO", AZUL)
    if t > GIRO + 1.5:
        texto(img, "¿Cuál crees que eres?", Y + 250, tam=66, color=P.AMARILLO)
        texto(img, "¿A, B o C?", Y + 340, tam=66, color=P.AMARILLO)
    return flash(img, i)


# Cortes en las pausas de la voz (segundos ya a 1,25x). Fin de la voz: unos 26,4 s.
CORTES = [0, 4.10, 10.70, 14.05, 18.80, 27.0]
FUNCIONES = [escena1, escena2, escena3, escena4, escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]
DING = CORTES[4] + GIRO  # segundo del vídeo del «¡LOS 3!»


def audio(total, ruta):
    """Ritmo propio + «ding» de sorpresa hecho con ffmpeg (sin música con derechos)."""
    ritmo(total, "tmp_ritmo.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", AUDIO, "-af", f"atempo={VEL},volume=1.6,apad",
                    "-t", str(total), "tmp_voz.wav"], check=True)
    expr = "0.6*sin(2*PI*880*t)*exp(-6*t)+0.4*sin(2*PI*1320*t)*exp(-8*t)"
    ms = int(DING * 1000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_ritmo.wav", "-i", "tmp_voz.wav",
                    "-f", "lavfi", "-t", "0.8", "-i", f"aevalsrc={expr}:s=44100",
                    "-filter_complex", f"[0:a]volume=0.18[r];[2:a]adelay={ms}|{ms},volume=0.4,apad[b];"
                    "[1:a][r][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")
    os.remove("tmp_voz.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.9)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        ESCENAS[1][0](int(1.0 * FPS)).convert("RGB").save("prueba/2a.png")
        ESCENAS[3][0](int(1.0 * FPS)).convert("RGB").save("prueba/4a.png")
        ESCENAS[4][0](int(1.5 * FPS)).convert("RGB").save("prueba/5a.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = CORTES[-1]
    audio(total, "tmp_audio.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_audio.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    for k, (fn, dur) in enumerate(ESCENAS):
        for i in range(int(round(CORTES[k + 1] * FPS)) - int(round(CORTES[k] * FPS))):
            p.stdin.write(fn(i).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove("tmp_audio.wav")
    print("hecho:", SALIDA)
