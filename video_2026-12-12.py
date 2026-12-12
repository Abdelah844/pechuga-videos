# Vídeo 2026-12-12: "¿Los abdominales quitan la tripa? 🤔" CON voz (ElevenLabs «Antonio», hecha por el dueño, 1,25x). Tipo: enseñar.
# Del calendario (12 dic). Mito: no se quema grasa solo de una zona (maldita.es, vitonica.com).
# Formato «Adivina»: «¿Adiós tripa?» A) SÍ / B) NO.
#   1. Gancho: «Pechuga hace 1.000 abdominales al día» (contador volando) + apuesta A / B.
#   2. Día 30: 30.000 abdominales… se mira la tripa: ¡IGUAL! («¡¿QUÉ?!»)
#   3. Por qué: no puedes quemar grasa SOLO de una zona. El cuerpo la quita de TODO el cuerpo.
#   4. Lo que SÍ funciona: comer bien, moverte más y constancia. Los abdominales: para hacerlos FUERTES.
#   5. Respuesta: B) NO… solo con abdominales. «¿Lo sabías?» Bucle: «Abdominal 1.001…»
#   python3 video_2026-12-12.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-12.py          -> crea videos/2026-12-12.mp4 (voz + ritmo bajito + «¡ding!»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-12.mp4"
AUDIO = "audio/2026-12-12.mp3"
VEL = 1.25  # aceleración de la voz
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (110, 110, 120)
CX, BASE, S = 480, 1650, 0.78


def con_tripa(pj):
    """Pechuga con tripita redonda debajo del pecho."""
    pj = pj.copy()
    d = ImageDraw.Draw(pj)
    d.ellipse([350 - 150, 560, 350 + 150, 700], fill=P.CREMA, outline=P.NEGRO, width=7)
    d.ellipse([343, 623, 357, 637], fill=P.NEGRO)  # ombligo
    return pj


NORMAL = con_tripa(P.dibujar())
MIEDO = con_tripa(P.dibujar(cara="miedo"))
ORGULLO = con_tripa(P.dibujar(cara="orgulloso"))
FLEX = con_tripa(P.dibujar(cara="orgulloso", brazos="arriba"))


def esterilla(d):
    d.rounded_rectangle([170, 1610, 820, 1660], 20, fill=(70, 140, 200), outline=(0, 0, 0), width=6)


def abdominal(img, t, pj, vel=7.0, x=CX):
    """Pechuga haciendo abdominales: se inclina adelante y atrás sobre la esterilla."""
    ang = 18 * math.sin(t * vel)
    p = pj.resize((int(pj.width * S), int(pj.height * S)), Image.LANCZOS)
    p = p.rotate(ang, resample=Image.BICUBIC, expand=True, center=(p.width / 2, p.height))
    img.paste(p, (int(x - p.width / 2), int(BASE - p.height + 20)), p)


def apuesta(d, y):
    cartel(d, 480, y, "A) SÍ, adiós tripa", VERDE)
    cartel(d, 480, y + 115, "B) NO", P.ROJO)


def escena1(i):  # gancho: 1.000 abdominales al día + apuesta
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    esterilla(d)
    abdominal(img, t, ORGULLO, vel=9)
    texto(img, "Pechuga hace 1.000 abdominales al día", Y - 10, tam=72, color=P.AMARILLO)
    n = min(1000, int(120 + t * 420))
    cartel(d, 760, 900, f"{n}", AZUL)
    if i == 0 or t > 0.8:
        texto(img, "¿Adiós tripa?", Y + 190, tam=70)
        apuesta(d, Y + 330)
    return flash(img, i)


GIRO = 2.8  # segundo de la escena 2 en el que se mira la tripa


def escena2(i):  # día 30: 30.000 abdominales… tripa IGUAL
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 480, Y + 20, "Día 30", GRIS)
    if t < GIRO:
        esterilla(d)
        abdominal(img, t, NORMAL, vel=14)
        texto(img, "30.000 abdominales…", Y + 100, tam=66)
        for k in range(3):  # sudor
            gota(d, 380 + k * 110, 900 + ((t * 300 + k * 90) % 200))
    else:
        texto(img, "Se mira la tripa…", Y + 100, tam=66)
        sx = 10 * math.sin(t * 50) if t < GIRO + 0.5 else 0
        pegar(img, MIEDO, CX + sx, BASE, S)
        d.line([CX + 230, 1210, CX + 140, 1290], fill=P.AMARILLO, width=14)  # flecha a la tripa
        d.polygon([(CX + 120, 1310), (CX + 125, 1260), (CX + 165, 1285)], fill=P.AMARILLO)
        cartel(d, 480, Y + 260, "Tripa: IGUAL", P.ROJO)
        if t > GIRO + 0.6:
            cartel(d, 480, 780, "¡¿QUÉ?!", AZUL)
    return flash(img, i)


def escena3(i):  # por qué: no se quema grasa solo de una zona
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "No quemas grasa", Y - 10, tam=74)
    texto(img, "SOLO de una zona", Y + 80, tam=74, color=P.AMARILLO)
    pegar(img, NORMAL, CX, BASE, S)
    if t > 1.7:
        cartel(d, 480, Y + 260, "El cuerpo la quita de TODO", AZUL)
        # bolitas de grasa que salen de todo el cuerpo (no solo de la tripa)
        for k in range(8):
            a = k * 2 * math.pi / 8
            r = 200 + ((t - 1.7) * 160 + k * 25) % 230
            x, y = CX + r * math.cos(a), 1280 + 0.9 * r * math.sin(a)
            d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=P.AMARILLO, outline=(0, 0, 0), width=5)
    return flash(img, i)


def escena4(i):  # lo que SÍ funciona
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "Lo que SÍ funciona:", Y - 10, tam=74, color=P.AMARILLO)
    lista = ["1) Comer bien", "2) Moverte más", "3) Constancia (meses)"]
    for k, frase in enumerate(lista):
        if i == 0 or t > 1.3 + k * 0.6:
            cartel(d, 480, Y + 140 + k * 115, frase, VERDE)
    pegar(img, FLEX if int(t * 3) % 2 else ORGULLO, CX, BASE, S)
    if t > 3.3:
        cartel(d, 480, Y + 500, "¿Abdominales? Sí:", AZUL)
        cartel(d, 480, Y + 615, "para hacerlos FUERTES", AZUL)
    return flash(img, i)


def escena5(i):  # respuesta B + pregunta encima. Bucle: «Abdominal 1.001…»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "¿Adiós tripa?", Y - 10, tam=74)
    if t > 0.3:
        cartel(d, 480, Y + 130, "B) ¡NO!", P.ROJO)
        texto(img, "(solo con abdominales, no)", Y + 200, tam=52)
    if t > 1.5:
        texto(img, "¿Lo sabías?", Y + 300, tam=80, color=P.AMARILLO)
    esterilla(d)
    if t > 3.0:  # bucle: vuelve a empezar
        abdominal(img, t, ORGULLO, vel=9)
        cartel(d, 760, 900, "1.001…", AZUL)
    else:
        pegar(img, MIEDO, CX, BASE, S)
    return flash(img, i)


# Cortes en las pausas de la voz (segundos ya a 1,25x). Fin de la voz: 19,2 s.
CORTES = [0, 3.70, 7.86, 10.96, 16.06, 19.8]
FUNCIONES = [escena1, escena2, escena3, escena4, escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]
DING = CORTES[1] + GIRO + 0.6  # segundo del vídeo del «¡¿QUÉ?!»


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
        ESCENAS[1][0](int(0.8 * FPS)).convert("RGB").save("prueba/2a.png")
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
