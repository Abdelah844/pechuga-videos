# Vídeo 2026-12-21: "Pechuga en la cena de Navidad" (SIN voz). Tipo: situación.
# Del calendario (fila 21 dic, fecha especial de Navidad: va antes que las filas atrasadas).
# Formato «Adivina» + lista con contador: «¿Cuántos platos se come?» A) 2 / B) 5 / C) TODOS.
#   1. Gancho: Pechuga con gorro de Navidad en la mesa: «Tranquilos, estoy en VOLUMEN». Apuesta A/B/C.
#   2. 1/3 LANGOSTINOS: «Es proteína». Se vacía el plato y el pecho crece un poco.
#   3. 2/3 CORDERO: «Más proteína». El pecho crece más.
#   4. 3/3 TURRÓN: «Lleva almendra… ¡PROTEÍNA!» (+ ding) -> cartel: «Turrón = sobre todo AZÚCAR». Cara de miedo.
#   5. Respuesta: C) ¡TODOS! (y le sale tripa). Consejo correcto: volumen = comer un POCO más de lo
#      que gastas, no la mesa entera. Pregunta encima: «¿Quién más está en volumen? Comenta YO».
#      Bucle: llega otro plato: «¿Otro poquito?».
#   python3 video_2026-12-21.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-21.py          -> crea videos/2026-12-21.mp4 (ritmo propio + «ding»)
import math, os, subprocess, sys
from PIL import ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo
v13 = import_module("video_2026-12-13")
con_tripa, turron, contador = v13.con_tripa, v13.turron, v13.contador

SALIDA = "videos/2026-12-21.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
MORADO = (140, 70, 190)
CX, BASE, S = 480, 1665, 0.85
MESA_Y = 1500


def gorro(pj):
    """Pone a Pechuga un gorro de Navidad (sobre la cresta)."""
    pj = pj.copy()
    d = ImageDraw.Draw(pj)
    d.polygon([(225, 205), (475, 205), (560, 70)], fill=P.ROJO, outline=P.NEGRO, width=7)
    d.rounded_rectangle([215, 185, 485, 230], 20, fill="white", outline=P.NEGRO, width=7)
    d.ellipse([530, 40, 590, 100], fill="white", outline=P.NEGRO, width=7)
    return pj


def pj(pecho=1.0, cara="orgulloso", brazos="abajo", tripa=0):
    img = P.dibujar(pecho=pecho, cara=cara, brazos=brazos)
    if tripa:
        img = con_tripa(img, tripa)
    return gorro(img)


FELIZ = pj()
FLEX = pj(brazos="arriba")
P2 = pj(pecho=1.15)
P3 = pj(pecho=1.3, brazos="arriba")
P4 = pj(pecho=1.4, tripa=150)
P4_MIEDO = pj(pecho=1.4, cara="miedo", tripa=150)
FINAL = pj(pecho=1.45, tripa=185)


def mesa(d):
    """Mesa con mantel rojo; tapa las patas de Pechuga."""
    d.rectangle([40, MESA_Y, 1040, MESA_Y + 40], fill=(200, 40, 40), outline=(0, 0, 0), width=7)
    d.polygon([(40, MESA_Y + 40), (1040, MESA_Y + 40), (1000, MESA_Y + 220), (80, MESA_Y + 220)],
              fill=(170, 30, 30), outline=(0, 0, 0))
    for x in range(80, 1000, 90):  # festón blanco del mantel
        d.ellipse([x, MESA_Y + 25, x + 40, MESA_Y + 55], fill="white")
    d.rectangle([0, MESA_Y + 220, W, H], fill=(58, 58, 64))


def vela(d, x, t):
    d.rectangle([x - 14, MESA_Y - 110, x + 14, MESA_Y], fill="white", outline=(0, 0, 0), width=5)
    h = 30 + 6 * math.sin(t * 18)
    d.ellipse([x - 12, MESA_Y - 110 - h, x + 12, MESA_Y - 105], fill=P.AMARILLO, outline=(200, 90, 0), width=3)


def plato(d, x, y):
    d.ellipse([x - 150, y - 40, x + 150, y + 40], fill="white", outline=(0, 0, 0), width=6)


def langostinos(d, x, y, n):
    plato(d, x, y)
    for k in range(n):
        cx = x - 100 + k * 50
        d.arc([cx - 30, y - 60, cx + 30, y], 200, 360, fill=(240, 110, 60), width=22)


def cordero(d, x, y, queda):
    plato(d, x, y)
    if queda > 0:
        r = int(90 * queda)
        d.ellipse([x - r, y - 30 - r // 2, x + r, y + 10], fill=(150, 80, 40), outline=(0, 0, 0), width=5)
    d.line([x + 60, y - 30, x + 140, y - 80], fill="white", width=18)  # el hueso siempre queda
    d.ellipse([x + 125, y - 100, x + 160, y - 65], fill="white", outline=(0, 0, 0), width=4)


def comer(t):
    """Pequeño bote de Pechuga al masticar."""
    return -18 * abs(math.sin(t * 10))


def opciones(d, y):
    cartel(d, 480, y, "A) 2 platos", AZUL)
    cartel(d, 480, y + 115, "B) 5 platos", VERDE)
    cartel(d, 480, y + 230, "C) TODOS", MORADO)


def base_escena(t, personaje, dx=0, dy=0):
    img = FONDO.copy()
    pegar(img, personaje, CX + dx, BASE + dy, S)
    d = ImageDraw.Draw(img)
    mesa(d)
    vela(d, 900, t)
    return img, d


def escena1(i):  # gancho + apuesta
    t = i / FPS
    img, d = base_escena(t, FELIZ if int(t * 2) % 2 == 0 else FLEX)
    texto(img, "Cena de Navidad", Y - 120, tam=60, color=P.AMARILLO)
    texto(img, "«Tranquilos, estoy en VOLUMEN»", Y - 30, tam=66)
    if t > 1.1:
        texto(img, "¿Cuántos platos se come?", Y + 115, tam=56, color=P.AMARILLO)
        opciones(d, Y + 255)
    return flash(img, i)


def escena2(i):  # 1/3 langostinos
    t = i / FPS
    img, d = base_escena(t, FELIZ if t < 1.5 else P2, dy=comer(t))
    contador(d, 1)
    cartel(d, 540, Y - 30, "LANGOSTINOS", (240, 110, 60))
    texto(img, "«Es proteína»", Y + 90, tam=72, color=P.AMARILLO)
    langostinos(d, 480, MESA_Y - 10, max(0, 5 - int(t * 2)))
    return flash(img, i)


def escena3(i):  # 2/3 cordero
    t = i / FPS
    img, d = base_escena(t, P2 if t < 1.5 else P3, dy=comer(t))
    contador(d, 2)
    cartel(d, 540, Y - 30, "CORDERO", (150, 80, 40))
    texto(img, "«Más proteína»", Y + 90, tam=72, color=P.AMARILLO)
    cordero(d, 480, MESA_Y - 10, max(0.0, 1 - t / 2.4))
    return flash(img, i)


GIRO4 = 1.5  # segundo de la escena 4 en que sale «Turrón = sobre todo AZÚCAR»
BUCLE5 = 3.4  # segundo de la escena 5 en que llega otro plato
DING = 3.2 + 3.0 + 3.0 + GIRO4


def escena4(i):  # 3/3 turrón -> giro
    t = i / FPS
    tiembla = 10 * math.sin(t * 50) if t > GIRO4 else 0
    img, d = base_escena(t, P4 if t < GIRO4 else P4_MIEDO, dx=tiembla)
    contador(d, 3)
    cartel(d, 540, Y - 30, "TURRÓN", (180, 140, 60))
    texto(img, "«Lleva almendra… ¡PROTEÍNA!»", Y + 80, tam=62, color=P.AMARILLO)
    if t > GIRO4:
        cartel(d, 480, Y + 300, "Turrón = sobre todo AZÚCAR", P.ROJO)
        texto(img, "«¡¿QUÉ?!»", Y + 400, tam=80)
    turron(d, 760, MESA_Y - 50)
    return flash(img, i)


def escena5(i):  # respuesta + consejo + pregunta + bucle
    t = i / FPS
    img, d = base_escena(t, FINAL)
    texto(img, "C) ¡TODOS!… y repite", Y - 110, tam=70, color=P.AMARILLO)
    texto(img, "Volumen = comer un POCO más de lo que gastas.", Y + 10, tam=48)
    texto(img, "No la mesa entera.", Y + 130, tam=48)
    if t > 1.6:
        cartel(d, 480, Y + 290, "¿Quién más? Comenta «YO»", VERDE)
    if t > BUCLE5:  # bucle: llega otro plato
        x = 1200 - min(1, (t - BUCLE5) / 0.6) * 720
        langostinos(d, x, MESA_Y - 10, 5)
        texto(img, "«¿Otro poquito?»", Y + 420, tam=60, color=P.AMARILLO)
    return flash(img, i)


ESCENAS = [(escena1, 3.2), (escena2, 3.0), (escena3, 3.0), (escena4, 3.4), (escena5, 4.6)]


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
