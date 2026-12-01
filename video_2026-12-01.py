# Vídeo 2026-12-01: "¿Sudar más quema más grasa?" (SIN voz). Tipo: enseñar (mito).
# Lo correcto: el sudor sirve para ENFRIAR el cuerpo. El peso que pierdes sudando es
# AGUA y vuelve al beber. La grasa se quema con el gasto de energía, no con el sudor.
# Fuentes: maldita.es (16/01/2020), vitonica.com, fitia.app.
#   python3 video_2026-12-01.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-01.py          -> crea videos/2026-12-01.mp4 (con ritmo propio)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo

SALIDA = "videos/2026-12-01.mp4"
Y = 330  # títulos más abajo para que no se corten en la cuadrícula del perfil
AZUL = (90, 170, 255)
VERDE = (60, 160, 70)
GRIS = (130, 130, 140)


def con_sudaderas(pj, capas=3):
    """Pone a Pechuga 3 sudaderas, una encima de otra (se ven los bordes)."""
    capa = Image.new("RGBA", pj.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    colores = [GRIS, P.ROJO, AZUL][:capas]
    for k, c in enumerate(colores):
        e = 18 * (len(colores) - 1 - k)  # la de fuera es la más grande
        d.ellipse([350 - 190 - e, 300 - e, 350 + 190 + e, 680 + e], fill=c, outline=(0, 0, 0), width=7)
        for s in (-1, 1):  # mangas
            x = 350 + s * (200 + e)
            d.ellipse([x - 45, 400 - e, x + 45, 600 + e], fill=c, outline=(0, 0, 0), width=7)
    # cremallera y bolsillo de la de fuera
    d.line([350, 390, 350, 690], fill=(0, 0, 0), width=6)
    d.rounded_rectangle([270, 560, 430, 640], 20, outline=(0, 0, 0), width=6)
    # cortar todo lo que tapa la cabeza (cuello de la sudadera)
    d.rectangle([0, 0, 700, 388], fill=(0, 0, 0, 0))
    d.line([210, 388, 490, 388], fill=(0, 0, 0), width=8)
    out = pj.copy()
    out.alpha_composite(capa)
    return out


NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
SUD_ORG = con_sudaderas(ORGULLO)
SUD_MIEDO = con_sudaderas(MIEDO)


def sudor(d, t, cx, cy, n=6, vel=320):
    for k in range(n):
        x = cx + (-260 if k % 2 else 260) + (k // 2) * 25 * (1 if k % 2 else -1)
        y = cy + ((t * vel) + k * 110) % 450
        gota(d, x, y, 20)


def bascula(d, x, y, kg, color=VERDE):
    d.rounded_rectangle([x - 230, y - 40, x + 230, y + 50], 18, fill=(225, 225, 230),
                        outline=(0, 0, 0), width=7)
    d.rounded_rectangle([x - 150, y - 28, x + 150, y + 38], 8, fill=(30, 40, 30))
    d.text((x, y + 5), kg, font=fuente(56), fill=color, anchor="mm")


def botella(d, x, y):
    d.rounded_rectangle([x - 35, y - 110, x + 35, y + 90], 18, fill=(150, 215, 255),
                        outline=(0, 0, 0), width=6)
    d.rectangle([x - 18, y - 140, x + 18, y - 110], fill=AZUL, outline=(0, 0, 0), width=5)
    d.rectangle([x - 35, y - 30, x + 35, y + 20], fill="white", outline=(0, 0, 0), width=4)
    d.text((x, y - 5), "H2O", font=fuente(28), fill=AZUL, anchor="mm")


def termometro(d, x, y, nivel):
    d.rounded_rectangle([x - 28, y - 260, x + 28, y + 40], 28, fill="white", outline=(0, 0, 0), width=7)
    d.ellipse([x - 55, y + 10, x + 55, y + 120], fill=P.ROJO, outline=(0, 0, 0), width=7)
    d.rectangle([x - 14, y + 30 - nivel * 270, x + 14, y + 40], fill=P.ROJO)


def escena1(i):  # gancho: Pechuga con 3 sudaderas
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 5 * math.sin(t * 35)
    pegar(img, SUD_ORG, W / 2 - 60 + sx, 1660, 1.05)
    sudor(d, t, W / 2 - 60, 900)
    if t > 0.5:
        cartel(d, 830, 760, "x3 SUDADERAS", P.ROJO)
    texto(img, "Pechuga entrena con 3 sudaderas", Y, tam=80)
    return flash(img, i)


def escena2(i):  # suda a mares y la báscula "baja"
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    salto = abs(math.sin(t * 7)) * 40  # hace saltos sin parar
    r = 60 + min(t, 3) * 70  # charco que crece
    d.ellipse([480 - r * 1.8, 1560, 480 + r * 1.8, 1560 + r * 0.4], fill=(120, 200, 255),
              outline=(0, 0, 0), width=5)
    kg = 1.0 * min(1, t / 2.5)
    bascula(d, 480, 1530, f"-{kg:.1f} kg")
    pegar(img, SUD_MIEDO, 480, 1551 - salto, 0.9)
    sudor(d, t, 480, 820, n=8, vel=420)
    texto(img, "Suda a mares…", Y - 40, tam=80)
    if t > 2.0:
        texto(img, "«¡He perdido 1 kg de grasa!»", Y + 80, tam=66, color=P.AMARILLO)
    return flash(img, i)


def escena3(i):  # bebe agua y el kilo vuelve
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    bascula(d, 430, 1530, "-1.0 kg" if t < 1.5 else "0.0 kg", VERDE if t < 1.5 else P.ROJO)
    pegar(img, NORMAL if t < 1.5 else MIEDO, 430, 1555, 0.95)
    botella(d, 640, 1050 - 20 * abs(math.sin(t * 6)))
    if t < 1.5:
        d.text((280, 900), "*glu glu*", font=fuente(54), fill="white", anchor="mm",
               stroke_width=6, stroke_fill=(0, 0, 0))
    texto(img, "Bebe agua y…", Y - 40, tam=80)
    if t > 1.5:
        texto(img, "¡El kilo ha vuelto!", Y + 80, tam=80, color=P.ROJO)
        texto(img, "Era AGUA, no grasa", 600, tam=66, color=AZUL)
    return flash(img, i)


def escena4(i):  # el consejo correcto
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    termometro(d, 190, 1250, 0.85 - 0.45 * min(1, t / 2.5))
    pegar(img, FLEX, 600, 1660, 0.9)
    texto(img, "El sudor sirve para ENFRIARTE", Y - 40, tam=74, color=AZUL)
    if t > 1.2:
        texto(img, "La grasa se quema moviéndote y comiendo bien. No sudando.",
              Y + 180, tam=60, color=P.AMARILLO)
    return flash(img, i)


def escena5(i):  # pregunta final
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    for k in range(12):  # rayos
        a = k * math.pi / 6 + t * 1.2
        d.polygon([(W / 2, 1150), (W / 2 + 1100 * math.cos(a), 1150 + 1100 * math.sin(a)),
                   (W / 2 + 1100 * math.cos(a + 0.16), 1150 + 1100 * math.sin(a + 0.16))],
                  fill=(80, 60, 95))
    pegar(img, ORGULLO, W / 2 - 60 + 5 * math.sin(t * 6), 1700, 0.95 * (1 + 0.1 * math.exp(-t * 8)))
    texto(img, "¿Lo sabías?", Y, tam=96, color=P.AMARILLO)
    if t > 0.5:
        cartel(d, 300, 640, "SÍ", VERDE)
        cartel(d, 640, 640, "NO", P.ROJO)
    if t > 1.0:
        texto(img, "Contesta en comentarios", 760, tam=62)
    return flash(img, i)


# Cortes en múltiplos de 0,5 s (ritmo de 120 ppm)
ESCENAS = [(escena1, 3.0), (escena2, 4.0), (escena3, 4.0), (escena4, 4.5), (escena5, 3.5)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.8)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](10).convert("RGB").save("prueba/0.png")  # el primer segundo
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
