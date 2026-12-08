# Vídeo 2026-12-08: "POV: quieres la máquina 📱" (SIN voz). Tipo: situación. Del calendario.
# Gancho: «Lleva 20 minutos ahí» + apuesta «¿Cuánto aguanta Pechuga esperando?» (A 5 min / B 1 hora / C 1 año).
# Pechuga espera, envejece y le sale barba. Giro final: cuando por fin le toca… saca SU móvil.
# Final en bucle: ahora es otro pollo el que espera (vuelve a empezar).
#   python3 video_2026-12-08.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-08.py          -> crea videos/2026-12-08.mp4 (ritmo propio + «tic-tac»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageOps
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash y el ritmo
v30 = import_module("video_2026-11-30")  # móvil y reloj
cartel, flash, ritmo = v29.cartel, v29.flash, v29.ritmo
movil, reloj = v30.movil, v30.reloj

SALIDA = "videos/2026-12-08.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (210, 210, 220)

MAQ = 330                       # centro de la máquina (izquierda)
SM, BM = 0.7, 1480             # pollo sentado en la máquina: escala y base
CX, BASE, S = 790, 1650, 0.74   # Pechuga esperando (derecha)


def pollo_gris(cara="normal", brazos="abajo"):
    """Otro pollo del gym (gris) para que no se confunda con Pechuga."""
    pj = P.dibujar(cara=cara, brazos=brazos)
    alfa = pj.getchannel("A")
    gris = ImageOps.colorize(pj.convert("L"), black=P.NEGRO, white=(190, 200, 215)).convert("RGBA")
    gris.putalpha(alfa)
    return gris


NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
GRIS_N = pollo_gris()
GRIS_M = pollo_gris(cara="miedo")
GRIS_O = pollo_gris(cara="orgulloso")


def maquina(d):
    """Máquina de press de pecho: columna de pesas detrás y asiento con respaldo."""
    x = MAQ
    d.rectangle([x - 210, 790, x + 210, 820], fill=(70, 70, 80), outline=(0, 0, 0), width=6)
    for xx in (x - 200, x + 180):
        d.rectangle([xx, 790, xx + 20, 1480], fill=(70, 70, 80), outline=(0, 0, 0), width=5)
    for k in range(9):  # pila de discos
        d.rectangle([x - 90, 1050 + k * 42, x + 90, 1086 + k * 42], fill=(40, 40, 46),
                    outline=(0, 0, 0), width=4)
    d.rectangle([x - 150, 1330, x + 150, 1380], fill=P.ROJO, outline=(0, 0, 0), width=6)  # asiento
    d.rectangle([x - 20, 1380, x + 20, 1480], fill=(30, 30, 34))
    d.text((x, 860), "PRESS PECHO", font=fuente(40), fill="white", anchor="mm",
           stroke_width=4, stroke_fill=(0, 0, 0))


def agarres(d):
    """Asas de la máquina, por delante del que está sentado."""
    for s in (-1, 1):
        d.line([MAQ + s * 200, 980, MAQ + s * 240, 1180], fill=(90, 90, 100), width=22)
        d.line([MAQ + s * 240, 1180, MAQ + s * 180, 1200], fill=(20, 20, 24), width=26)


def sentado(img, pj, con_movil=True, bob=0.0):
    d = ImageDraw.Draw(img)
    maquina(d)
    pegar(img, pj, MAQ, BM + bob, SM)
    agarres(d)
    if con_movil:
        movil(d, MAQ + 40, BM - 900 * SM + 560 * SM + bob, 0.9)  # delante del pico
    return d


def barba(img, cx, base, s, largo):
    """Barba blanca bajo el pico de Pechuga (largo en píxeles de la imagen de 700x900)."""
    if largo <= 0:
        return
    d = ImageDraw.Draw(img)
    def p(x, y):
        return (cx + (x - 350) * s, base - 900 * s + y * s)
    pts = [p(270, 335), p(430, 335), p(400, 360 + largo * 0.6), p(350, 360 + largo),
           p(300, 360 + largo * 0.6)]
    d.polygon(pts, fill=(240, 240, 240), outline=(0, 0, 0))
    d.line(pts + [pts[0]], fill=(0, 0, 0), width=5)
    for k in range(3):  # pelillos
        a = p(320 + k * 30, 360)
        b = p(330 + k * 20, 340 + largo * 0.8)
        d.line([a, b], fill=(190, 190, 190), width=4)


def telarana(d, x, y, r):
    for a in range(0, 91, 30):
        ang = math.radians(a)
        d.line([x, y, x + r * math.cos(ang), y + r * math.sin(ang)], fill=(230, 230, 235), width=3)
    for k in (0.35, 0.65, 1.0):
        pts = [(x + r * k * math.cos(math.radians(a)), y + r * k * math.sin(math.radians(a)))
               for a in range(0, 91, 30)]
        d.line(pts, fill=(230, 230, 235), width=3)


def apuesta(d, y=650):
    cartel(d, 185, y, "A) 5 min", AZUL)
    cartel(d, 540, y, "B) 1 hora", VERDE)
    cartel(d, 878, y, "C) 1 año", P.ROJO)


def escena1(i):  # gancho: lleva 20 min con el móvil. ¿Cuánto aguanta Pechuga? A / B / C
    t = i / FPS
    img = FONDO.copy()
    d = sentado(img, GRIS_N, bob=4 * math.sin(t * 3))
    pegar(img, NORMAL, CX, BASE, S)
    texto(img, "POV: quieres la máquina", Y - 5, tam=58)
    texto(img, "Lleva 20 minutos ahí…", Y + 95, tam=64, color=P.AMARILLO)
    texto(img, "¿Cuánto aguanta Pechuga?", 540, tam=56, color=GRIS)
    apuesta(d, 690)
    return flash(img, i)


def escena2(i):  # minuto 45: «¿Te queda mucho?» … «Un segundo» (y sigue con el móvil)
    t = i / FPS
    img = FONDO.copy()
    d = sentado(img, GRIS_N)
    tap = 12 * abs(math.sin(t * 10))  # Pechuga da golpecitos con la pata
    pegar(img, MIEDO if t > 1.8 else NORMAL, CX, BASE - tap, S)
    cartel(d, 540, Y + 40, "MINUTO 45", (90, 90, 100))
    if t > 0.4:
        cartel(d, 700, 560, "¿Te queda mucho?", AZUL)
    if t > 1.6:
        cartel(d, 330, 700, "Un segundo…", (110, 110, 120))
    if t > 2.4:
        gota(d, CX + 160, 1060 + (t - 2.4) * 60)
    return flash(img, i)


MESES = ["ENERO", "MARZO", "JUNIO", "AGOSTO", "OCTUBRE", "DICIEMBRE"]


def escena3(i):  # pasan los meses: le sale barba y telarañas
    t = i / FPS
    img = FONDO.copy()
    d = sentado(img, GRIS_N)
    largo = min(220, t * 70)
    pegar(img, MIEDO, CX, BASE, S)
    barba(img, CX, BASE, S, largo)
    mes = MESES[min(len(MESES) - 1, int(t / 0.55))]
    cartel(d, 540, Y + 40, mes, P.ROJO)
    texto(img, "Pechuga sigue esperando…", Y + 130, tam=56)
    if t > 1.5:
        telarana(d, CX + 120, 1000, 120)
        telarana(d, MAQ + 200, 830, 140)
    return flash(img, i)


def escena4(i):  # 1 año después: ¡se levanta! Pechuga, con barba, por fin se sienta
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "1 AÑO después…", Y - 10, tam=80, color=P.AMARILLO)
    if t < 1.5:  # el gris se levanta y se va (sin dejar de mirar el móvil)
        maquina(d)
        agarres(d)
        x = MAQ - (t / 1.5) * 500
        pegar(img, GRIS_N, x, BASE, SM)
        movil(d, x + 40, BASE - 900 * SM + 560 * SM, 0.9)
        cartel(d, 540, Y + 150, "¡SE LEVANTA!", VERDE)
        pegar(img, MIEDO, CX, BASE, S)
        barba(img, CX, BASE, S, 220)
    else:  # Pechuga se sienta, feliz
        d = sentado(img, ORGULLO, con_movil=False)
        barba(img, MAQ, BM, SM, 220)
        texto(img, "¡POR FIN!", Y + 120, tam=96, color=VERDE)
        if t > 2.4:
            texto(img, "Pero entonces…", 600, tam=64)
    return flash(img, i)


def escena5(i):  # el giro: saca SU móvil… y ahora espera otro (bucle). Respuesta: C + pregunta
    t = i / FPS
    img = FONDO.copy()
    d = sentado(img, ORGULLO, con_movil=True)
    barba(img, MAQ, BM, SM, 220)
    pegar(img, GRIS_M, CX, BASE - 8 * abs(math.sin(t * 9)), S)  # ahora espera otro
    texto(img, "«Solo miro una cosa…»", Y - 10, tam=62, color=P.AMARILLO)
    if t > 1.0:
        texto(img, "Respuesta: C… y ahora es él", Y + 90, tam=54, color=GRIS)
    if t > 1.0:
        cartel(d, 790, 860, "MINUTO 1", (90, 90, 100))
    if t > 2.0:
        cartel(d, 380, 680, "SÍ", P.ROJO)
        cartel(d, 680, 680, "A DIARIO", VERDE)
        texto(img, "¿Os pasa?", 520, tam=74, color=P.AMARILLO)
    return flash(img, i)


ESCENAS = [(escena1, 3.5), (escena2, 3.5), (escena3, 3.5), (escena4, 3.5), (escena5, 4.5)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.85)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        ESCENAS[3][0](int(0.7 * FPS)).convert("RGB").save("prueba/4a.png")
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
