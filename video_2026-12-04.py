# Vídeo 2026-12-04: "Habéis elegido… 😬" (SIN voz). Tipo: participación (resultado de la votación).
# Votación del 3 dic: ganó B = BRAZO (1 voto a 0).
# Consejo correcto: curl sin balancear el cuerpo (codo quieto, bajar despacio) y no olvidar el
# tríceps, que es la parte más grande del brazo.
#   python3 video_2026-12-04.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-04.py          -> crea videos/2026-12-04.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, ritmo, mancuerna, manos = v29.cartel, v29.flash, v29.ritmo, v29.mancuerna, v29.manos

SALIDA = "videos/2026-12-04.mp4"
Y = 330  # título más abajo para que no se corte en la cuadrícula del perfil
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (200, 200, 210)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
MIEDO_ARRIBA = P.dibujar(cara="miedo", brazos="arriba")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")


def escena1(i):  # gancho: habéis votado… B
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 6 * math.sin(t * 40) if t > 1.0 else 0  # tiembla al ver el resultado
    pegar(img, ORGULLO if t < 1.0 else MIEDO, W / 2 - 60 + sx, 1660, 0.95)
    texto(img, "Habéis votado… y Pechuga lo paga", Y, tam=76, color=P.AMARILLO)
    if t > 0.4:
        z = 1 + 0.15 * math.exp(-(t - 0.4) * 8)
        d.text((W / 2 - 60, 640), "B = BRAZO", font=fuente(int(110 * z)), fill="white", anchor="mm",
               stroke_width=10, stroke_fill=P.ROJO)
    if t > 1.2:
        texto(img, "(ganó 1 a 0)", 750, tam=56, color=GRIS)
    return flash(img, i)


def escena2(i):  # así NO: balancea todo el cuerpo con mucho peso
    t = i / FPS
    img = FONDO.copy()
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(capa)
    cx, base, s = W / 2 - 60, 1660, 0.95
    arriba = math.sin(t * 6) > 0
    pegar(capa, MIEDO_ARRIBA if arriba else MIEDO, cx, base, s)
    for k, (x, y) in enumerate(manos(cx, base, s, arriba)):
        mancuerna(dc, x, y, "25 kg" if k == 0 else "", 1.2)
    angulo = 14 * math.sin(t * 6)  # todo el cuerpo se balancea
    capa = capa.rotate(angulo, center=(cx, base), resample=Image.BICUBIC)
    img = img.convert("RGBA")
    img.alpha_composite(capa)
    d = ImageDraw.Draw(img)
    texto(img, "Así NO:", Y, tam=96, color=P.ROJO)
    if t > 0.6:
        texto(img, "Mucho peso y balanceas todo el cuerpo", 460, tam=60)
    return flash(img.convert("RGB"), i)


def escena3(i):  # así SÍ: menos peso, codo quieto, baja despacio
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cx, base, s = W / 2 - 60, 1660, 0.95
    arriba = (t % 1.5) < 0.6  # sube rápido, baja despacio
    pegar(img, FLEX if arriba else ORGULLO, cx, base, s)
    for k, (x, y) in enumerate(manos(cx, base, s, arriba)):
        mancuerna(d, x, y, "10 kg" if k == 0 else "", 0.9, color=VERDE)
    texto(img, "Así SÍ:", Y, tam=96, color=(110, 210, 120))
    if t > 0.5:
        texto(img, "Codo quieto", 460, tam=64)
    if t > 1.3:
        texto(img, "y baja despacio", 550, tam=64)
    return flash(img, i)


def escena4(i):  # el dato: el tríceps es la parte más grande del brazo
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    for k in range(12):  # rayos
        a = k * math.pi / 6 + t * 1.2
        d.polygon([(W / 2, 1150), (W / 2 + 1100 * math.cos(a), 1150 + 1100 * math.sin(a)),
                   (W / 2 + 1100 * math.cos(a + 0.16), 1150 + 1100 * math.sin(a + 0.16))],
                  fill=(80, 60, 95))
    pegar(img, MIEDO, W / 2 - 60, 1660, 0.95)
    texto(img, "No olvides el TRÍCEPS:", Y, tam=80, color=P.AMARILLO)
    if t > 0.6:
        texto(img, "es la parte más grande del brazo", 540, tam=64)
    if t > 1.8:
        cartel(d, W / 2 - 60, 780, "«¿¿El de ATRÁS??»", P.ROJO)
    return flash(img, i)


def escena5(i):  # pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, FLEX, 400 + 5 * math.sin(t * 6), 1660, 0.85)
    texto(img, "¿Qué entrenas más?", Y, tam=88, color=P.AMARILLO)
    if t > 0.3:
        cartel(d, 300, 640, "BÍCEPS", AZUL)
    if t > 0.6:
        cartel(d, 740, 640, "TRÍCEPS", P.ROJO)
    if t > 1.0:
        texto(img, "Contesta en comentarios", 780, tam=62)
    return flash(img, i)


# Cortes en múltiplos de 0,5 s (ritmo de 120 ppm). Total 17 s.
ESCENAS = [(escena1, 3.0), (escena2, 3.5), (escena3, 4.0), (escena4, 3.5), (escena5, 3.0)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.8)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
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
