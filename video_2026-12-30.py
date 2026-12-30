# Vídeo 2026-12-30: "3 errores de principiante en el gym (Parte 1)" (SIN voz: solo 22 créditos de vidIQ).
# Tipo: enseñar. Del calendario: fila del 19 dic (la más antigua sin hacer; no hay fecha especial con fila
# antes del próximo vídeo, viernes 1 ene).
# Formato: lista con contador 1/3-3/3, el más gracioso el último.
#   1. Gancho: «Si empiezas en el gym, mira esto». «3 errores de principiante». «Pechuga los comete TODOS».
#   2. Error 1/3: copiar la rutina de un culturista (6 días, 2 horas, 30 series) → Pechuga se desmaya.
#      Consejo: empieza con una rutina sencilla, cuerpo entero 3 días a la semana.
#   3. Error 2/3: cambiar de rutina cada semana (rutina A, B, C, D…) → Pechuga mareado.
#      Consejo: dale tiempo, unas 8 semanas o más con la misma.
#   4. Error 3/3: no apuntar pesos. «¿Cuánto levanté la semana pasada?»… «¿200 kg?» → ¡PUM!, aplastado.
#      Consejo: apunta pesos y repeticiones, así sabes si mejoras.
#   5. Pregunta: «¿Cuál has cometido tú? ¿1, 2 o 3?» + «Parte 2 en el próximo vídeo». Bucle: Pechuga
#      sale de debajo de la barra con una libreta y otra hoja de rutina: «El lunes, rutina NUEVA…».
#   Fuentes: fitgeneration.es (cada cuánto cambiar de rutina) y elcorteingles.es (errores fitness comunes).
#   python3 video_2026-12-30.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-30.py          -> crea videos/2026-12-30.mp4 (ritmo propio a 0,5 + «pum» + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")
cartel, flash = v29.cartel, v29.flash
ritmo = import_module("video_2026-11-27b").ritmo

SALIDA = "videos/2026-12-30.mp4"
VOL_RITMO = 0.5
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
MORADO = (140, 70, 190)
BASE = 1650

FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
ORGULLO = P.dibujar(cara="orgulloso")
MIEDO = P.dibujar(cara="miedo")
NORMAL = P.dibujar()


def contador(d, n):
    d.rounded_rectangle([60, 40, 250, 130], 25, fill=P.ROJO, outline=(0, 0, 0), width=7)
    d.text((155, 85), f"{n}/3", font=fuente(60), fill="white", anchor="mm", stroke_width=4,
           stroke_fill=(0, 0, 0))


def hoja(d, x, y, titulo, lineas, ang_color=(255, 255, 250)):
    """Hoja de rutina en la mano."""
    d.rectangle([x - 150, y - 190, x + 150, y + 190], fill=ang_color, outline=(0, 0, 0), width=7)
    d.text((x, y - 145), titulo, font=fuente(40), fill=P.ROJO, anchor="mm")
    for k, l in enumerate(lineas):
        d.text((x, y - 70 + k * 62), l, font=fuente(34), fill=(40, 40, 40), anchor="mm")


def libreta(d, x, y):
    d.rounded_rectangle([x - 110, y - 140, x + 110, y + 140], 12, fill=(60, 130, 200), outline=(0, 0, 0), width=7)
    for k in range(6):
        d.ellipse([x - 125, y - 120 + k * 45, x - 95, y - 95 + k * 45], fill="white", outline=(0, 0, 0), width=4)
    d.text((x + 10, y - 60), "PESOS", font=fuente(38), fill="white", anchor="mm", stroke_width=3,
           stroke_fill=(0, 0, 0))
    for k in range(3):
        d.line([x - 70, y + k * 40, x + 85, y + k * 40], fill="white", width=5)


def barra(d, x, y, discos=2, ancho=420):
    d.line([x - ancho, y, x + ancho, y], fill=(200, 200, 210), width=18)
    for s in (-1, 1):
        for k in range(discos):
            px = x + s * (ancho - 40 - k * 46)
            alto = 110 + 25 * min(discos, 3)
            d.rounded_rectangle([px - 20, y - alto, px + 20, y + alto], 8, fill=(40, 40, 45),
                                outline=(0, 0, 0), width=5)


def estrellas(d, cx, cy, t):
    for k in range(4):
        a = t * 5 + k * math.pi / 2
        x, y = cx + 110 * math.cos(a), cy + 40 * math.sin(a)
        d.text((x, y), "★", font=fuente(60), fill=P.AMARILLO, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))


# ---------- escenas ----------
def escena1(i):  # gancho
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    bob = 10 * abs(math.sin(t * 6))
    pegar(img, FLEX, 540, BASE - bob, 0.85)
    texto(img, "Si empiezas en el gym, mira esto", Y - 160, tam=62, color=P.AMARILLO)
    cartel(d, 540, Y + 40, "3 errores de principiante", P.ROJO)
    if t > T_TODOS1:
        cartel(d, 540, Y + 160, "Pechuga los comete TODOS", MORADO)
    return flash(img, i)


T_TODOS1 = 1.2
T_CAE2 = 1.3
T_CONSEJO2 = 2.0


def escena2(i):  # error 1: copiar la rutina de un culturista
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 1)
    texto(img, "Copiar la rutina de un culturista", Y - 160, tam=60, color=P.AMARILLO)
    if t < T_CAE2:
        pegar(img, ORGULLO, 330, BASE, 0.8)
        hoja(d, 760, 1150, "MR. OLIMPIA", ["6 días", "2 horas", "30 series", "¡Fácil!"])
    else:  # desmayado, tumbado en el suelo
        pj = MIEDO.rotate(90, expand=True)
        pegar(img, pj, 380, 1640, 0.75)
        estrellas(d, 170, 1290, t)
        hoja(d, 870, 1400, "MR. OLIMPIA", ["6 días", "2 horas", "30 series", "¡Fácil!"])
    if t > T_CONSEJO2:
        cartel(d, 540, Y + 60, "Empieza sencillo:", VERDE)
        cartel(d, 540, Y + 175, "cuerpo entero, 3 días", VERDE)
    return flash(img, i)


T_CONSEJO3 = 2.0
RUTINAS = ["RUTINA A", "RUTINA B", "RUTINA C", "RUTINA D", "RUTINA E", "RUTINA F"]


def escena3(i):  # error 2: cambiar de rutina cada semana
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 2)
    texto(img, "Cambiar de rutina cada semana", Y - 160, tam=60, color=P.AMARILLO)
    k = min(int(t / 0.35), len(RUTINAS) - 1)
    mareo = 14 * math.sin(t * 8) * min(1, t / 1.5)
    pj = (NORMAL if t < 1.0 else MIEDO).rotate(mareo, expand=True, resample=Image.BICUBIC)
    pegar(img, pj, 330, BASE + 40, 0.8)
    colores = [(255, 255, 250), (255, 240, 200), (220, 240, 255), (230, 255, 220), (255, 225, 235), (240, 230, 255)]
    hoja(d, 770, 1150, RUTINAS[k], [f"Semana {k + 1}", "¿Y ahora", "qué toca?"], colores[k])
    if t > T_CONSEJO3:
        cartel(d, 540, Y + 60, "Dale tiempo: unas 8", VERDE)
        cartel(d, 540, Y + 175, "semanas con la misma", VERDE)
    return flash(img, i)


T_PIENSA4 = 0.2
T_200_4 = 1.3
T_PUM4 = 1.9
T_CONSEJO4 = 2.4


def escena4(i):  # error 3: no apuntar pesos (el más gracioso)
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    texto(img, "No apuntar los pesos", Y - 160, tam=66, color=P.AMARILLO)
    if t < T_PUM4:
        pegar(img, NORMAL if t < T_200_4 else ORGULLO, 540, BASE, 0.8)
        frase = "«¿Cuánto levanté la semana pasada?»" if t < T_200_4 else "«¿200 kg? Seguro»"
        texto(img, frase, Y + 0, tam=56)
        if t >= T_200_4:
            barra(d, 540, 930, discos=4)
            d.text((540, 740), "200 kg", font=fuente(60), fill="white", anchor="mm", stroke_width=6,
                   stroke_fill=(0, 0, 0))
    else:  # ¡PUM! aplastado bajo la barra
        aplast = P.dibujar(cara="miedo").resize((700, 300))
        pegar(img, aplast, 540, BASE, 0.8)
        temblor = 12 * math.sin(t * 50) * max(0, 1 - (t - T_PUM4) * 2)
        barra(d, 540 + temblor, 1430, discos=4)
        if t < T_PUM4 + 0.5:
            texto(img, "¡PUM!", 1150, tam=120, color=P.ROJO)
        if t > T_CONSEJO4:
            cartel(d, 540, Y + 30, "Apunta pesos y repeticiones", VERDE)
            cartel(d, 540, Y + 145, "Así sabes si mejoras", VERDE)
    return flash(img, i)


T_PREG5 = 0.2
T_BUCLE5 = 2.8


def escena5(i):  # pregunta + parte 2 + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < T_BUCLE5:
        pegar(img, MIEDO, 330, BASE, 0.8)
        libreta(d, 760, 1200)
        texto(img, "«Vale… me compro una libreta»", Y - 160, tam=54, color=P.AMARILLO)
    else:  # bucle: ya tiene otra rutina «nueva»
        pegar(img, ORGULLO, 330, BASE - 10 * abs(math.sin(t * 6)), 0.8)
        hoja(d, 770, 1150, "RUTINA G", ["¡NUEVA!", "6 días", "2 horas"], (255, 250, 210))
        texto(img, "«El lunes, rutina NUEVA…»", Y - 160, tam=58, color=P.AMARILLO)
    if t > T_PREG5:
        cartel(d, 540, Y + 30, "¿Cuál has cometido tú?", AZUL)
        cartel(d, 540, Y + 145, "¿1, 2 o 3?", MORADO)
        cartel(d, 540, Y + 260, "Parte 2 en el próximo vídeo", P.ROJO)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.8), (escena3, 3.8), (escena4, 4.2), (escena5, 4.2)]


def audio(total, ruta):
    """Ritmo propio + «pum» al caer la barra y al desmayarse + «ding» en la pregunta (todo con ffmpeg)."""
    ritmo(total, "tmp_ritmo.wav")
    ding = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    pum = "0.9*sin(2*PI*(55+120*exp(-t*25))*t)*exp(-t*9)"
    ini = [sum(dur for _, dur in ESCENAS[:k]) for k in range(len(ESCENAS))]
    golpes = [ini[1] + T_CAE2, ini[3] + T_PUM4]
    md = int((ini[4] + T_PREG5) * 1000)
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
        escena2(int(0.6 * FPS)).convert("RGB").save("prueba/2a.png")
        escena4(int(1.0 * FPS)).convert("RGB").save("prueba/4a.png")
        escena4(int(1.6 * FPS)).convert("RGB").save("prueba/4b.png")
        escena5(int(1.0 * FPS)).convert("RGB").save("prueba/5a.png")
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
