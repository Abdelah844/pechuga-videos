# Vídeo 2026-12-11: "Tu primera semana en el gym vs. Pechuga" (SIN voz). Tipo: situación. Del calendario.
# Formato «Adivina»: «Día 1 en el gimnasio: ¿quién lo hace PEOR?» A) el novato / B) Pechuga.
#   1. Gancho + apuesta A / B (los dos en pantalla).
#   2. A) El novato: mira todo, no toca nada (signos «?»).
#   3. B) Pechuga con gafas de sol: «Yo controlo»… empuja la puerta que pone TIRAR («¡PUM!»).
#   4. Pechuga «calienta» con 100 kg: la barra ni se mueve. Consejo correcto: el 1.er día, poco peso
#      y aprender la técnica.
#   5. Respuesta: ¡PECHUGA! (el novato preguntó al monitor). Pregunta: «¿Cómo fue tu primer día?»
#      Bucle: «Mañana: DÍA 2…» y vuelve la puerta.
#   python3 video_2026-12-11.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-11.py          -> crea videos/2026-12-11.mp4 (ritmo propio + «pum»)
import math, os, subprocess, sys
from PIL import ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, manos y el ritmo
cartel, flash, ritmo, manos = v29.cartel, v29.flash, v29.ritmo, v29.manos
barra = import_module("video_2026-12-02").barra


def persona_normal(d, cx, base):
    """El novato (igual que en video_entrada.py; ese archivo no se importa porque crea imágenes al cargarlo)."""
    gris, negro = (170, 175, 185), (35, 35, 40)
    d.ellipse([cx - 70, base - 560, cx + 70, base - 420], fill=gris, outline=negro, width=7)
    d.rounded_rectangle([cx - 90, base - 410, cx + 90, base - 160], 40, fill=gris, outline=negro, width=7)
    for dx in (-45, 45):
        d.line([cx + dx, base - 160, cx + dx, base], fill=negro, width=22)
    d.line([cx - 90, base - 380, cx - 140, base - 220], fill=negro, width=18)
    d.line([cx + 90, base - 380, cx + 140, base - 220], fill=negro, width=18)
    d.rectangle([cx + 120, base - 240, cx + 170, base - 170], fill=(60, 110, 200), outline=negro, width=5)

SALIDA = "videos/2026-12-11.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (110, 110, 120)
CX, BASE, S = 480, 1650, 0.78


def con_gafas(pj):
    """Pechuga con gafas de sol (la confianza falsa)."""
    pj = pj.copy()
    d = ImageDraw.Draw(pj)
    for s in (-1, 1):
        ox = 350 + s * 43
        d.rounded_rectangle([ox - 40, 240, ox + 40, 290], 14, fill=(15, 15, 20), outline=(0, 0, 0), width=4)
        d.line([ox - 25, 252, ox - 5, 252], fill=(120, 120, 140), width=5)  # brillo
    d.line([333, 255, 367, 255], fill=(0, 0, 0), width=6)
    return pj


MIEDO = P.dibujar(cara="miedo")
MIEDO_ARRIBA = P.dibujar(cara="miedo", brazos="arriba")
GAFAS = con_gafas(P.dibujar(cara="orgulloso"))
GAFAS_FLEX = con_gafas(P.dibujar(cara="orgulloso", brazos="arriba"))


def apuesta(d, y):
    cartel(d, 480, y, "A) El novato", GRIS)
    cartel(d, 480, y + 115, "B) Pechuga", P.ROJO)


def interrogantes(d, x, y, t):
    for k, (dx, dy) in enumerate([(-110, 0), (0, -70), (110, 0)]):
        if t > k * 0.35:
            sy = 10 * math.sin(t * 6 + k)
            d.text((x + dx, y + dy + sy), "?", font=fuente(110), fill=P.AMARILLO, anchor="mm",
                   stroke_width=7, stroke_fill=(0, 0, 0))


def puerta(d, x0=60, x1=300):
    d.rectangle([x0, 820, x1, 1480], fill=(120, 80, 50), outline=(0, 0, 0), width=8)
    d.rectangle([x0 + 25, 860, x1 - 25, 1080], fill=(150, 200, 230), outline=(0, 0, 0), width=6)  # cristal
    d.rounded_rectangle([x1 - 60, 1120, x1 - 35, 1260], 10, fill=(200, 200, 210), outline=(0, 0, 0), width=5)
    cx = (x0 + x1) / 2
    d.rounded_rectangle([cx - 85, 1290, cx + 85, 1360], 12, fill="white", outline=(0, 0, 0), width=5)
    d.text((cx, 1325), "TIRAR", font=fuente(44), fill=P.ROJO, anchor="mm")


def escena1(i):  # gancho: Día 1 en el gimnasio: ¿quién lo hace PEOR? A / B
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    persona_normal(d, 250, 1620)
    interrogantes(d, 250, 985, t + 1)
    pegar(img, GAFAS, 660, BASE, 0.7)
    texto(img, "Día 1 en el gimnasio:", Y - 10, tam=80, color=P.AMARILLO)
    texto(img, "¿Quién lo hace PEOR?", Y + 190, tam=70)
    if i == 0 or t > 0.6:
        apuesta(d, Y + 330)
    return flash(img, i)


def escena2(i):  # A) el novato: mira todo, no toca nada
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    x = 480 + 120 * math.sin(t * 2.2)  # va de un lado a otro, perdido
    persona_normal(d, x, 1560)
    interrogantes(d, x, 900, t)
    cartel(d, 480, Y + 20, "A) El novato", GRIS)
    texto(img, "Mira todo. No toca NADA.", Y + 100, tam=62)
    if t > 1.8:
        cartel(d, 480, Y + 280, "«¿Esto cómo se usa?»", AZUL)
    return flash(img, i)


GOLPE = 1.6  # segundo de la escena 3 en el que choca con la puerta


def escena3(i):  # B) Pechuga «Yo controlo»… y empuja la puerta que pone TIRAR
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    puerta(d)
    cartel(d, 480, Y + 20, "B) Pechuga", P.ROJO)
    if t < GOLPE:
        texto(img, "«Tranquilos, yo controlo»", Y + 100, tam=62)
        x = 720 - 300 * (t / GOLPE)  # camina hacia la puerta con chulería
        pegar(img, GAFAS_FLEX if int(t * 4) % 2 else GAFAS, x, BASE - 15 * abs(math.sin(t * 8)), S)
    else:
        texto(img, "La puerta pone TIRAR…", Y + 100, tam=62)
        sx = 14 * math.sin(t * 50) if t < GOLPE + 0.5 else 0
        pegar(img, MIEDO, 440 + sx, BASE, S)
        cartel(d, 560, 760, "¡PUM!", P.ROJO)
        for k in range(3):  # estrellitas del golpe
            a = t * 4 + k * 2.1
            d.text((440 + 150 * math.cos(a), 700 + 40 * math.sin(a)), "*", font=fuente(90),
                   fill=P.AMARILLO, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    return flash(img, i)


def escena4(i):  # «calienta» con 100 kg: la barra ni se mueve + consejo correcto
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "Calentamiento:", Y - 10, tam=74, color=P.AMARILLO)
    texto(img, "100 kg", Y + 80, tam=74, color=P.AMARILLO)
    falla = t > 1.0
    baja = int(min(1, max(0, (t - 1.0) / 0.6)) * 90)  # se va aplastando
    (x1, y1), (x2, y2) = manos(CX, BASE + baja, S, True)
    pegar(img, MIEDO_ARRIBA if falla else GAFAS_FLEX, CX, BASE + baja, S)
    sx = 6 * math.sin(t * 45) if falla else 0
    by = y1 - 130 if not falla else BASE + baja - 520  # arriba… y luego encima de la cabeza
    barra(d, (x1 + x2) / 2 + sx, by, discos=4, ancho=340, dobla=40 if falla else 0)
    if falla:
        texto(img, "No se mueve ni 1 cm", Y + 180, tam=62)
    if t > 2.0:
        cartel(d, 480, Y + 330, "Truco: el 1.er día, POCO peso", VERDE)
        cartel(d, 480, Y + 445, "y aprende la técnica", VERDE)
    return flash(img, i)


def escena5(i):  # respuesta: ¡PECHUGA! + pregunta encima. Bucle: «Mañana: DÍA 2…»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    persona_normal(d, 230, 1560)
    pegar(img, MIEDO, 650, BASE, 0.7)
    texto(img, "¿Quién lo hizo peor?", Y - 10, tam=72)
    if t > 0.6:
        cartel(d, 480, Y + 130, "B) ¡PECHUGA!", P.ROJO)
    if t > 1.2:
        cartel(d, 480, Y + 245, "El novato preguntó: BIEN", VERDE)
    if t > 1.9:
        texto(img, "¿Cómo fue tu primer día?", Y + 340, tam=70, color=P.AMARILLO)
    if t > 2.8:  # bucle: vuelve a empezar
        cartel(d, 480, 920, "Mañana: DÍA 2…", AZUL)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.3), (escena3, 3.6), (escena4, 3.8), (escena5, 3.8)]
PUM = 3.0 + 3.3 + GOLPE  # segundo del vídeo en el que suena el golpe


def audio(total, ruta):
    """Ritmo propio + «pum» grave hecho con ffmpeg (sin música con derechos)."""
    ritmo(total, "tmp_ritmo.wav")
    expr = "0.9*sin(2*PI*(120*t))*exp(-12*t)+0.3*(random(0)*2-1)*exp(-30*t)"
    ms = int(PUM * 1000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_ritmo.wav",
                    "-f", "lavfi", "-t", "0.5", "-i", f"aevalsrc={expr}:s=44100",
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
        ESCENAS[2][0](int(0.8 * FPS)).convert("RGB").save("prueba/3a.png")
        ESCENAS[3][0](int(0.5 * FPS)).convert("RGB").save("prueba/4a.png")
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
