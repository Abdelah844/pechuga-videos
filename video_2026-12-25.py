# Vídeo 2026-12-25: "La gente normal vs. Pechuga después de Navidad" (SIN voz). Tipo: situación.
# Del calendario: fila del 26 dic («Después de Navidad», fecha especial antes del próximo vídeo, lunes 28).
# Formato «Adivina»: «¿Cuántos kilos ha cogido Pechuga?» A) 1 kg / B) 5 kg / C) 20 kg.
#   1. Gancho: «Volviendo al gym el 26:». Pechuga asoma la cabeza por la puerta (no se ve su cuerpo). Apuesta.
#   2. La gente normal: entra andando, un poco de tripa. «+1 kg. Vale, normal».
#   3. Pechuga: la puerta se abre y entra… RODANDO (una bola con cinta roja y patitas). «¡PUM!»
#   4. Se sube a la báscula: los números giran «???». Consejo correcto mientras tanto:
#      «Parte de ese peso es AGUA (sal y dulces), no todo es grasa» + «Come normal y entrena: baja en días».
#   5. Respuesta: C) ¡+20 KG! «¡¿QUÉ?!» + ding. Pechuga: «Es todo agua…». Pregunta encima:
#      «¿Cuántos kilos has cogido tú?». Bucle: ve un turrón, «¿Un trocito?», y vuelve a rodar.
#   Fuentes del consejo: houstonmethodist.org (peso de agua por sal e hidratos) y quironsalud.com
#   (tras los excesos, nada de dietas restrictivas: volver a comer normal y moverse).
#   python3 video_2026-12-25.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-25.py          -> crea videos/2026-12-25.mp4 (ritmo propio + «pum» + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")
cartel, flash = v29.cartel, v29.flash
ritmo = import_module("video_2026-11-27b").ritmo
persona_normal = import_module("video_2026-12-11").persona_normal
con_tripa = import_module("video_2026-12-13").con_tripa

SALIDA = "videos/2026-12-25.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
MORADO = (140, 70, 190)
GRIS = (110, 110, 120)
BASE = 1650
SUELO = 1480


def gorro(pj):
    """Gorro de Navidad encima de la cresta."""
    pj = pj.copy()
    d = ImageDraw.Draw(pj)
    d.polygon([(235, 175), (465, 175), (400, 40), (300, 70)], fill=P.ROJO, outline=P.NEGRO)
    d.ellipse([385, 20, 435, 70], fill="white", outline=P.NEGRO, width=4)
    d.rounded_rectangle([220, 160, 480, 205], 20, fill="white", outline=P.NEGRO, width=5)
    return pj


NORMAL = gorro(P.dibujar())
ORGULLO = gorro(P.dibujar(cara="orgulloso"))
MIEDO = gorro(P.dibujar(cara="miedo"))
GORDO_MIEDO = gorro(con_tripa(P.dibujar(pecho=1.4, cara="miedo"), 230))
GORDO = gorro(con_tripa(P.dibujar(pecho=1.4, cara="orgulloso"), 230))


def bola(tam=360):
    """Pechuga hecho una bola: cuerpo redondo, cara, cinta roja y patitas. Para hacerla rodar."""
    img = Image.new("RGBA", (tam * 2 + 80, tam * 2 + 80), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = tam + 40
    for dx in (-60, 60):  # patitas finísimas que asoman
        d.line([c + dx, c + tam - 20, c + dx * 1.3, c + tam + 35], fill=P.NARANJA, width=10)
    d.ellipse([c - tam, c - tam, c + tam, c + tam], fill=P.CREMA, outline=P.NEGRO, width=10)
    d.ellipse([c - 70, c - tam - 30, c + 70, c - tam + 60], fill=P.ROJO, outline=P.NEGRO, width=6)  # cresta
    d.rectangle([c - tam * 0.75, c - tam * 0.62, c + tam * 0.75, c - tam * 0.48], fill=P.ROJO,
                outline=P.NEGRO, width=6)  # cinta
    for s in (-1, 1):
        d.ellipse([c + s * 90 - 40, c - 160, c + s * 90 + 40, c - 70], fill="white", outline=P.NEGRO, width=6)
        d.ellipse([c + s * 90 - 12, c - 125, c + s * 90 + 12, c - 100], fill=P.NEGRO)
    d.polygon([(c - 40, c - 50), (c + 40, c - 50), (c, c + 15)], fill=P.AMARILLO, outline=P.NEGRO)
    d.ellipse([c - 30, c + 60, c + 30, c + 120], fill=(255, 200, 190))  # moflete / tripa
    return img


BOLA = bola()


def puerta(d, abierta=0.0, x0=40, x1=330):
    d.rectangle([x0, 900, x1, SUELO], fill=(70, 50, 40), outline=(0, 0, 0), width=7)
    if abierta < 1:
        xa = x0 + (x1 - x0) * abierta
        d.rectangle([xa, 900, x1, SUELO], fill=(150, 100, 60), outline=(0, 0, 0), width=7)
        d.ellipse([x1 - 50, 1180, x1 - 25, 1205], fill=P.AMARILLO, outline=(0, 0, 0), width=3)


def bascula(d, cx, y, display, color="white"):
    d.rounded_rectangle([cx - 230, y - 40, cx + 230, y + 30], 20, fill=(200, 205, 215), outline=(0, 0, 0), width=7)
    d.rounded_rectangle([cx - 120, y - 25, cx + 120, y + 18], 10, fill=(30, 40, 35), outline=(0, 0, 0), width=4)
    d.text((cx, y - 3), display, font=fuente(36), fill=color, anchor="mm")


def bascula_grande(d, display, color=(120, 255, 140)):
    """Pantalla de la báscula en grande, para que se lea el número."""
    d.rounded_rectangle([640, 1000, 1020, 1180], 25, fill=(30, 40, 35), outline=(0, 0, 0), width=8)
    d.text((830, 1090), display, font=fuente(84), fill=color, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))


def turron(d, x, y):
    d.rectangle([x - 90, y - 40, x + 90, y + 40], fill=(235, 215, 170), outline=(0, 0, 0), width=6)
    for k in range(-2, 3):
        d.ellipse([x + k * 32 - 10, y - 12, x + k * 32 + 10, y + 8], fill=(190, 150, 90))


def apuesta(d, y):
    cartel(d, 480, y, "A) 1 kg", AZUL)
    cartel(d, 480, y + 115, "B) 5 kg", VERDE)
    cartel(d, 480, y + 230, "C) 20 kg", MORADO)


# ---------- escenas ----------
def escena1(i):  # gancho: solo asoma la cabeza
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    puerta(d, 0.25, 600, 1000)
    asoma = 10 * math.sin(t * 5)
    cab = NORMAL.crop((0, 0, 700, 385))  # solo la cabeza (el cuerpo, escondido)
    cab = cab.resize((int(cab.width * 0.75), int(cab.height * 0.75)), Image.LANCZOS)
    img.paste(cab, (int(500 + asoma), 930), cab)
    d.rectangle([640, 1212, 1000, SUELO], fill=(150, 100, 60), outline=(0, 0, 0), width=7)  # tapa el cuello
    texto(img, "Volviendo al gym el 26:", Y - 110, tam=66, color=P.AMARILLO)
    if t > 1.0:
        texto(img, "¿Cuántos kilos ha cogido Pechuga?", Y - 5, tam=54)
        apuesta(d, Y + 210)
    return flash(img, i)


def escena2(i):  # la gente normal
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cx = min(540, -150 + t * 600)
    paso = 8 * abs(math.sin(t * 9)) if cx < 540 else 0
    if cx >= 540:
        bascula(d, 540, BASE + 10, "+1 kg")
    persona_normal(d, cx, BASE - paso - (25 if cx >= 540 else 0))
    d.ellipse([cx - 60, BASE - 330 - (25 if cx >= 540 else 0), cx + 100, BASE - 200 - (25 if cx >= 540 else 0)],
              fill=(170, 175, 185), outline=(35, 35, 40), width=6)  # tripita
    texto(img, "La gente normal:", Y - 40, tam=70, color=P.AMARILLO)
    if t > 1.6:
        cartel(d, 540, Y + 150, "+1 kg. «Vale, normal»", GRIS)
    return flash(img, i)


PUM3 = 1.0  # segundo de la escena 3 en que entra la bola


def escena3(i):  # Pechuga entra rodando
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    puerta(d, min(1, t / 0.6), 40, 330)
    texto(img, "Pechuga:", Y - 40, tam=80, color=P.AMARILLO)
    if t > PUM3:
        tt = t - PUM3
        x = 180 + min(1, tt / 1.6) * 420
        ang = -tt * 420 if tt < 1.6 else -1.6 * 420 + 15 * math.sin(tt * 20)
        b = BOLA.rotate(ang, resample=Image.BICUBIC)
        b = b.resize((int(b.width * 0.75), int(b.height * 0.75)), Image.LANCZOS)
        img.paste(b, (int(x - b.width / 2), int(SUELO + 40 - b.height)), b)
        if tt < 0.5:  # golpe
            for a in range(10):
                g = a * math.pi / 5
                d.line([200 + 120 * math.cos(g), 1200 + 120 * math.sin(g),
                        200 + 200 * math.cos(g), 1200 + 200 * math.sin(g)], fill=P.AMARILLO, width=10)
        texto(img, "«¡PUM!»", Y + 90, tam=96)
        if tt > 1.2:
            cartel(d, 540, Y + 260, "Entra… RODANDO", P.ROJO)
    return flash(img, i)


CONSEJO4 = 1.0
DIAS4 = 2.0


def escena4(i):  # báscula girando + consejo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    bascula(d, 400, BASE + 10, "")
    pegar(img, GORDO_MIEDO, 400 + 5 * math.sin(t * 40), BASE - 20, 0.72)
    num = ["???", "+3", "+8", "+12", "+15", "???", "+17", "???"][int(t * 8) % 8]
    bascula_grande(d, num, P.AMARILLO)
    texto(img, "La báscula…", Y - 110, tam=64, color=P.AMARILLO)
    if t > CONSEJO4:
        cartel(d, 540, Y + 30, "Ojo: parte de ese peso", VERDE)
        cartel(d, 540, Y + 145, "es AGUA (sal y dulces)", VERDE)
    if t > DIAS4:
        texto(img, "Come normal y entrena:", Y + 235, tam=50)
        texto(img, "el agua se va en unos días", Y + 300, tam=50)
    return flash(img, i)


BUCLE5 = 3.0
DING = 3.2 + 3.0 + 3.6 + 3.4  # «C) ¡+20 KG!» al empezar la escena 5
PUM = 3.2 + 3.0 + PUM3


def escena5(i):  # respuesta + pregunta + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < BUCLE5:
        bascula(d, 400, BASE + 10, "")
        pegar(img, GORDO_MIEDO if t < 1.2 else GORDO, 400, BASE - 20, 0.72)
        bascula_grande(d, "+20 kg", P.ROJO)
        texto(img, "C) ¡+20 KG!", Y - 130, tam=90, color=P.AMARILLO)
        texto(img, "«Es todo agua…»" if t > 1.2 else "«¡¿QUÉ?!»", Y - 15, tam=66)
    else:  # bucle: ve un turrón y vuelve a rodar
        tt = t - BUCLE5
        turron(d, 860, SUELO - 40)
        b = BOLA.rotate(-tt * 400, resample=Image.BICUBIC)
        b = b.resize((int(b.width * 0.7), int(b.height * 0.7)), Image.LANCZOS)
        x = 380 + tt * 250
        img.paste(b, (int(x - b.width / 2), int(SUELO + 40 - b.height)), b)
        texto(img, "«¿Un trocito?»", Y - 70, tam=80, color=P.AMARILLO)
    if t > 0.8:
        cartel(d, 540, Y + 150, "¿Cuántos kilos", VERDE)
        cartel(d, 540, Y + 265, "has cogido tú?", VERDE)
    return flash(img, i)


ESCENAS = [(escena1, 3.2), (escena2, 3.0), (escena3, 3.6), (escena4, 3.4), (escena5, 4.4)]


def audio(total, ruta):
    """Ritmo propio + «pum» + «ding» hechos con ffmpeg (sin música con derechos)."""
    ritmo(total, "tmp_ritmo.wav")
    ding = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    pum = "0.9*sin(2*PI*(55+120*exp(-t*25))*t)*exp(-t*9)"
    md, mp = int(DING * 1000), int(PUM * 1000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_ritmo.wav",
                    "-f", "lavfi", "-t", "0.8", "-i", f"aevalsrc={ding}:s=44100",
                    "-f", "lavfi", "-t", "0.6", "-i", f"aevalsrc={pum}:s=44100",
                    "-filter_complex", f"[0:a]volume={0.5 if SALIDA.endswith('25.mp4') else 0.2}[r];[1:a]adelay={md}|{md},volume=0.8,apad[b];"
                    f"[2:a]adelay={mp}|{mp},volume=1.0,apad[c];"
                    "[r][b][c]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.9)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        escena3(int(1.6 * FPS)).convert("RGB").save("prueba/3a.png")
        escena5(int(2.0 * FPS)).convert("RGB").save("prueba/5a.png")
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "voz":
        # Versión CON voz (vidIQ «Antonio», 5 líneas): cada escena dura lo que su línea de voz.
        # La voz se añade luego con vidiq_compose; aquí solo va el ritmo bajito + «pum» + «ding».
        SALIDA = "videos/2026-12-25b.mp4"
        ESCENAS = [(escena1, 6.03), (escena2, 3.63), (escena3, 3.00), (escena4, 9.09), (escena5, 7.33)]
        BUCLE5 = 5.0
        DING = 6.03 + 3.63 + 3.00 + 9.09
        PUM = 6.03 + 3.63 + PUM3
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
