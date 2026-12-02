# Vídeo 2026-11-29: "Drop set vs. superserie" (SIN voz). Tipo: enseñar.
# Drop set: el MISMO ejercicio, bajas el peso y sigues sin descansar.
# Superserie: DOS ejercicios seguidos sin descansar.
#   python3 video_2026-11-29.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-11-29.py          -> crea videos/2026-11-29.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

ritmo = import_module("video_2026-11-27b").ritmo  # mismo ritmo original (ffmpeg)

SALIDA = "videos/2026-11-29.mp4"
Y_TITULO = 330  # más abajo para que no se corte en la cuadrícula del perfil
AZUL = (90, 170, 255)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
CHETADO = P.dibujar(pecho=1.5, cara="orgulloso", brazos="arriba")


def titulo(img, frase, color=(255, 255, 255), tam=80, y=Y_TITULO):
    texto(img, frase, y, tam=tam, color=color)


def flash(img, i):
    # El fotograma 0 va SIN destello: TikTok lo usa de portada y saldría blanquecina.
    # El destello va en los fotogramas 1 y 2 (sigue marcando el cambio de escena).
    if i in (1, 2):
        img = Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), 0.6 if i == 1 else 0.3)
    return img


def mancuerna(d, x, y, kg, tam=1.0, color=P.ROJO, lado=-1):
    """Mancuerna vertical en la mano, con su peso escrito al lado (hacia fuera)."""
    a = int(60 * tam)
    d.line([x, y - a, x, y + a], fill=(190, 190, 200), width=int(16 * tam))
    for s in (-1, 1):
        d.rectangle([x - 42 * tam, y + s * a - 18 * tam, x + 42 * tam, y + s * a + 18 * tam],
                    fill=color, outline=(0, 0, 0), width=5)
    if kg:
        d.text((x + lado * 40, y - a - 60), kg, font=fuente(64), fill="white", anchor="mm",
               stroke_width=7, stroke_fill=(0, 0, 0))


def manos(cx, base, s, arriba):
    """Posición en pantalla de las manos de Pechuga (según personaje.py)."""
    if arriba:
        return [(cx + (lx - 350) * s, base - 900 * s + 235 * s) for lx in (155, 545)]
    return [(cx + (lx - 350) * s, base - 900 * s + 585 * s) for lx in (170, 530)]


def cartel(d, x, y, frase, color):
    f = fuente(56)
    w = d.textlength(frase, font=f)
    d.rounded_rectangle([x - w / 2 - 30, y - 50, x + w / 2 + 30, y + 50], 25, fill=color,
                        outline=(0, 0, 0), width=7)
    d.text((x, y), frase, font=f, fill="white", anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))


def escena1(i):  # gancho: Pechuga no sabe cuál es cuál
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 6 * math.sin(t * 40)
    pegar(img, MIEDO, W / 2 - 40 + sx, 1660, 1.1)
    cartel(d, 230, 690 + 12 * math.sin(t * 5), "DROP SET", P.ROJO)
    cartel(d, 680, 690 + 12 * math.sin(t * 5 + 2), "SUPERSERIE", AZUL)
    d.text((W / 2 + 230, 960), "?", font=fuente(140), fill=P.AMARILLO, anchor="mm",
           stroke_width=8, stroke_fill=(0, 0, 0))
    titulo(img, "¿Drop set o superserie? Casi todos los confunden", tam=76)
    return flash(img, i)


def escena2(i):  # drop set: mismo ejercicio, baja el peso sin descansar
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    fase = min(2, int(t / 1.4))  # cambia de peso cada 1,4 s
    kg = ["20 kg", "14 kg", "8 kg"][fase]
    tam = [1.25, 1.0, 0.75][fase]
    arriba = int(t * 3) % 2 == 0  # sube y baja: curl
    cx, base, s = W / 2 - 40, 1660, 1.05
    pegar(img, FLEX if arriba else NORMAL, cx, base, s)
    for k, (x, y) in enumerate(manos(cx, base, s, arriba)):
        mancuerna(d, x, y, kg if k == 0 else "", tam)
    if fase > 0:
        cartel(d, W / 2, 640, "¡SIN DESCANSO!", (60, 160, 70))
    for k, (x, y) in enumerate([(200, 900), (820, 860)]):
        gota(d, x, y + ((t * 260) + k * 150) % 300)
    titulo(img, "DROP SET:", color=P.ROJO, tam=90, y=Y_TITULO - 30)
    titulo(img, "el MISMO ejercicio y bajas el peso sin parar", tam=66, y=Y_TITULO + 80)
    return flash(img, i)


def escena3(i):  # superserie: dos ejercicios seguidos
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    # dos zonas: bíceps (izquierda) y tríceps (derecha)
    cartel(d, 230, 760, "1. BÍCEPS", AZUL)
    cartel(d, 760, 760, "2. TRÍCEPS", AZUL)
    lado = 0 if t < 2.0 else 1
    cx = 300 if lado == 0 else 700
    if 1.8 < t < 2.2:  # corre de un lado a otro
        cx = 300 + 400 * (t - 1.8) / 0.4
    arriba = int(t * 3) % 2 == 0
    pegar(img, FLEX if arriba else NORMAL, cx, 1660, 0.95)
    for x, y in manos(cx, 1660, 0.95, arriba):
        mancuerna(d, x, y, "", 0.8, color=AZUL)
    if 1.6 < t < 2.4:
        d.text((W / 2 - 40, 1050), "→", font=fuente(150), fill="white", anchor="mm",
               stroke_width=8, stroke_fill=(0, 0, 0))
    titulo(img, "SUPERSERIE:", color=AZUL, tam=90, y=Y_TITULO - 30)
    titulo(img, "DOS ejercicios seguidos sin descansar", tam=66, y=Y_TITULO + 80)
    return flash(img, i)


def escena4(i):  # la gracia: Pechuga lo hace todo... de pecho
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    for k in range(12):  # rayos
        a = k * math.pi / 6 + t * 1.2
        d.polygon([(W / 2, 1150), (W / 2 + 1100 * math.cos(a), 1150 + 1100 * math.sin(a)),
                   (W / 2 + 1100 * math.cos(a + 0.16), 1150 + 1100 * math.sin(a + 0.16))],
                  fill=(80, 60, 95))
    s = 1.15 * (1 + 0.12 * math.exp(-t * 8))
    pegar(img, CHETADO, W / 2 - 40, 1690, s)
    if t > 1.0:
        cartel(d, 300, 1150, "PECHO", P.ROJO)
        cartel(d, 760, 1250, "+ PECHO", AZUL)
    titulo(img, "Pechuga hace los dos… y siempre de PECHO", color=P.AMARILLO, tam=76)
    return flash(img, i)


def escena5(i):  # pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, FLEX, 400 + 5 * math.sin(t * 6), 1660, 0.9)
    texto(img, "¿Cuál usas tú?", Y_TITULO, tam=92, color=P.AMARILLO)
    if t > 0.4:
        cartel(d, 540, 640, "1 = DROP SET", P.ROJO)
    if t > 0.8:
        cartel(d, 540, 790, "2 = SUPERSERIE", AZUL)
    if t > 1.2:
        texto(img, "Comenta tu número", 920, tam=64)
    return flash(img, i)


# Cortes en múltiplos de 0,5 s (ritmo de 120 ppm)
ESCENAS = [(escena1, 3.0), (escena2, 4.5), (escena3, 4.0), (escena4, 3.0), (escena5, 3.5)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.6)).convert("RGB").save(f"prueba/{n + 1}.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    ritmo(total, "tmp_ritmo.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_ritmo.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    for fn, dur in ESCENAS:
        for i in range(int(dur * FPS)):
            p.stdin.write(fn(i).convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    os.remove("tmp_ritmo.wav")
    print("hecho:", SALIDA)
