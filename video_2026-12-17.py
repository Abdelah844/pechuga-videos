# Vídeo 2026-12-17: "¿Cardio o pesas? Tú decides" (SIN voz). Tipo: participación (votación).
# A = CARDIO, B = PESAS. Mañana (18 dic) sale el resultado con un consejo correcto.
#   1. Gancho: «Pechuga no sabe qué hacer hoy». Mira a un lado y a otro: CARDIO / PESAS.
#   2. A = CARDIO: 20 min de cinta. Las patas finas no pueden: «¿Con ESTAS patas?».
#   3. B = PESAS: «¡Pesas! ¡PECHO!»… y sale la letra pequeña: «*de PIERNA». Cara de miedo.
#   4. Votación: «Vota en comentarios: A o B». «Lo que más votéis, lo hace».
#      Remate: «Mañana: el resultado 😬». Bucle: vuelve la duda del principio.
#   python3 video_2026-12-17.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-17.py          -> crea videos/2026-12-17.mp4 (ritmo propio + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, gota, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, mancuerna, manos, ritmo = v29.cartel, v29.flash, v29.mancuerna, v29.manos, v29.ritmo

SALIDA = "videos/2026-12-17.mp4"
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (200, 200, 210)
NEGRO = (0, 0, 0)

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")


def espejo(pj):
    return pj.transpose(Image.FLIP_LEFT_RIGHT)


def interrogantes(d, t, x=540, y=900):
    for k, dx in enumerate((-260, 0, 260)):
        yy = y + 25 * math.sin(t * 5 + k)
        d.text((x + dx, yy), "?", font=fuente(150), fill=P.AMARILLO, anchor="mm",
               stroke_width=8, stroke_fill=NEGRO)


def cinta(d, t):
    """Cinta de correr con la banda moviéndose."""
    d.polygon([(170, 1650), (900, 1650), (940, 1720), (130, 1720)], fill=(45, 45, 52), outline=NEGRO)
    d.rectangle([130, 1720, 940, 1745], fill=(30, 30, 34))
    for k in range(9):  # rayas de la banda que se mueven hacia atrás
        x = 900 - ((k * 90 + t * 700) % 760)
        d.line([x, 1660, x - 30, 1715], fill=(100, 100, 110), width=8)
    d.line([860, 1650, 900, 1180], fill=(160, 160, 170), width=22)  # barra
    d.rounded_rectangle([820, 1120, 1000, 1220], 20, fill=(60, 60, 70), outline=NEGRO, width=6)
    d.text((910, 1170), "12 km/h", font=fuente(38), fill=(120, 255, 120), anchor="mm")


def lineas_velocidad(d, t):
    for k in range(5):
        x = 120 + ((k * 170 + t * 900) % 300)
        y = 1250 + k * 80
        d.line([x, y, x + 140, y], fill=(220, 220, 230), width=8)


def escena1(i):  # gancho: no sabe qué hacer
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "Pechuga no sabe qué hacer hoy", Y - 60, tam=76, color=P.AMARILLO)
    cartel(d, 270, Y + 220, "CARDIO", AZUL)
    cartel(d, 810, Y + 220, "PESAS", P.ROJO)
    interrogantes(d, t)
    mira = NORMAL if int(t * 2) % 2 == 0 else espejo(NORMAL)  # mira a un lado y a otro
    pegar(img, mira, 540, 1700, 0.6)
    if t > 1.5:
        cartel(d, 540, Y + 380, "TÚ DECIDES", VERDE)
    return flash(img, i)


def escena2(i):  # A = cardio
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 30, "A = CARDIO", AZUL)
    texto(img, "20 minutos de cinta", Y + 70, tam=70)
    cinta(d, t)
    lineas_velocidad(d, t)
    bote = -40 * abs(math.sin(t * 14))
    tiembla = 8 * math.sin(t * 45) if t > 1.4 else 0
    pegar(img, NORMAL if t < 1.4 else MIEDO, 520 + tiembla, 1720 + bote, 0.6)
    d = ImageDraw.Draw(img)
    if t > 1.4:
        gota(d, 300, 1080)
        gota(d, 760, 1020)
        texto(img, "«¿Con ESTAS patas?»", Y + 220, tam=70, color=P.AMARILLO)
    return flash(img, i)


def escena3(i):  # B = pesas… de pierna
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 540, Y - 30, "B = PESAS", P.ROJO)
    if t < 1.5:
        texto(img, "«¡Pesas! ¡PECHO!»", Y + 70, tam=76, color=P.AMARILLO)
        late = 1 + 0.04 * math.sin(t * 10)
        pegar(img, FLEX, 540, 1700, 0.6 * late)
        d = ImageDraw.Draw(img)
        for mx, my in manos(540, 1700, 0.6 * late, True):
            mancuerna(d, mx, my, "", 1.0)
    else:
        texto(img, "«¡Pesas! ¡PECHO!»", Y + 70, tam=76, color=GRIS)
        tiembla = 6 * math.sin(t * 45)
        pegar(img, MIEDO, 540 + tiembla, 1700, 0.6)
        d = ImageDraw.Draw(img)
        # la letra pequeña aparece haciéndose grande
        tam = int(min(1, (t - 1.5) / 0.3) * 80) + 10
        d.text((540, Y + 260), "*de PIERNA", font=fuente(tam), fill=P.ROJO, anchor="mm",
               stroke_width=6, stroke_fill="white")
    return flash(img, i)


DING = 3.0 + 3.4 + 3.4 + 0.1  # el «ding» suena al empezar la votación


def escena4(i):  # votación + remate + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "Vota en comentarios:", Y - 60, tam=74, color=P.AMARILLO)
    late = 1 + 0.06 * math.sin(t * 8)
    for x, frase, color in ((300, "A = CARDIO", AZUL), (780, "B = PESAS", P.ROJO)):
        f = fuente(int(56 * late))
        w = d.textlength(frase, font=f)
        d.rounded_rectangle([x - w / 2 - 30, Y + 130 - 55, x + w / 2 + 30, Y + 130 + 55], 25,
                            fill=color, outline=NEGRO, width=7)
        d.text((x, Y + 130), frase, font=f, fill="white", anchor="mm", stroke_width=4, stroke_fill=NEGRO)
    if t > 0.8:
        texto(img, "¡Lo más votado, lo hace!", Y + 250, tam=64)
    mira = MIEDO if int(t * 2) % 2 == 0 else espejo(MIEDO)
    pegar(img, mira, 540, 1700, 0.6)
    d = ImageDraw.Draw(img)
    gota(d, 330, 1250)
    if t > 2.4:
        cartel(d, 540, Y + 460, "Mañana: el resultado", VERDE)
    if t > 3.8:  # bucle: vuelve la duda del principio
        interrogantes(d, t, y=1000)
    return flash(img, i)


ESCENAS = [(escena1, 3.0), (escena2, 3.4), (escena3, 3.4), (escena4, 5.2)]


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
        ESCENAS[2][0](int(0.6 * FPS)).convert("RGB").save("prueba/3a.png")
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
