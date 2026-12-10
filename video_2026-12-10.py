# Vídeo 2026-12-10: "Curl martillo vs. curl de bíceps" (CON voz). Tipo: enseñar. Del calendario.
# Voz: ElevenLabs «Antonio», generada GRATIS por el dueño (audio/2026-12-10.mp3, 23 s),
# acelerada a 1,25x (mismo tono) -> ~18,4 s. Cada escena dura lo que su frase.
# Gancho: «¿Cuál hace el brazo más ancho?» + apuesta A) curl normal / B) curl martillo.
# Consejo correcto (fitgeneration.es, vitonica.com):
#   - Curl normal (palma hacia arriba): trabaja más el BÍCEPS.
#   - Curl martillo (palma mirando hacia dentro): trabaja más el BRAQUIAL y el ANTEBRAZO.
#   - El braquial está DEBAJO del bíceps: si crece, empuja el bíceps y el brazo se ve más ancho.
#   - Respuesta final: lo mejor es hacer LOS DOS.
# Mini-sorpresa: Pechuga se toma lo de «martillo» al pie de la letra y clava un clavo («¡TOC!»).
# Bucle: al final vuelven los carteles A / B del principio.
#   python3 video_2026-12-10.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-10.py          -> crea videos/2026-12-10.mp4 (voz + ritmo bajito + «toc»)
import math, os, subprocess, sys
from PIL import ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, ritmo, mancuerna, manos = v29.cartel, v29.flash, v29.ritmo, v29.mancuerna, v29.manos

SALIDA = "videos/2026-12-10.mp4"
AUDIO = "audio/2026-12-10.mp3"
VEL = 1.25  # aceleración de la voz
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (90, 90, 100)
CX, BASE, S = 480, 1650, 0.78

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
MIEDO_ARRIBA = P.dibujar(cara="miedo", brazos="arriba")
CHETADO = P.dibujar(pecho=1.25, cara="orgulloso", brazos="arriba")


def mancuerna_h(d, x, y, tam=1.0, color=P.ROJO):
    """Mancuerna tumbada: así se ve el agarre con la palma hacia ARRIBA (curl normal)."""
    a = int(60 * tam)
    d.line([x - a, y, x + a, y], fill=(190, 190, 200), width=int(16 * tam))
    for s in (-1, 1):
        d.rectangle([x + s * a - 18 * tam, y - 42 * tam, x + s * a + 18 * tam, y + 42 * tam],
                    fill=color, outline=(0, 0, 0), width=5)


def curl(img, d, arriba, tipo, color=P.ROJO, pj=(FLEX, ORGULLO), dx=0.0):
    pegar(img, pj[0] if arriba else pj[1], CX + dx, BASE, S)
    for x, y in manos(CX + dx, BASE, S, arriba):
        if tipo == "normal":
            mancuerna_h(d, x, y, 0.9, color)
        else:
            mancuerna(d, x, y, "", 0.9, color=color)


def apuesta(d, aparecen=2, y=640):
    for n, (frase, color) in enumerate([("A) Curl normal", AZUL), ("B) Curl martillo", VERDE)][:aparecen]):
        cartel(d, 480, y + n * 115, frase, color)


def escena1(i):  # gancho: ¿cuál hace el brazo más ancho? A / B
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    sx = 5 * math.sin(t * 40)
    pegar(img, MIEDO, CX + sx, BASE, S)
    texto(img, "¿Cuál hace el brazo más ANCHO?", Y - 10, tam=74, color=P.AMARILLO)
    apuesta(d, 2 if (i == 0 or t > 0.6) else 1, y=Y + 280)
    d.text((820, 1060), "?", font=fuente(150), fill=P.AMARILLO, anchor="mm",
           stroke_width=8, stroke_fill=(0, 0, 0))
    return flash(img, i)


def escena2(i):  # A) curl normal: palma hacia arriba -> más bíceps
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    curl(img, d, (t * 2.2) % 1 < 0.5, "normal", AZUL)
    cartel(d, 480, Y + 20, "A) Curl normal", AZUL)
    texto(img, "Palma hacia ARRIBA", Y + 100, tam=64)
    if t > 2.0:
        cartel(d, 480, Y + 260, "Trabaja más: BÍCEPS", GRIS)
    return flash(img, i)


def clavo(d, x, y, hundido):
    d.rectangle([x - 8, y - 90 + hundido, x + 8, y], fill=(170, 170, 180), outline=(0, 0, 0), width=3)
    d.rectangle([x - 30, y - 104 + hundido, x + 30, y - 88 + hundido], fill=(170, 170, 180),
                outline=(0, 0, 0), width=3)


def escena3(i):  # B) martillo… Pechuga clava un clavo (¡TOC!) y luego lo hace bien
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    cartel(d, 480, Y + 20, "B) Curl martillo", VERDE)
    if t < 2.4:  # lo entiende al pie de la letra
        d.rectangle([560, 1420, 900, 1480], fill=(150, 100, 60), outline=(0, 0, 0), width=6)  # tabla
        golpe = int(t * 3) % 2 == 1
        hundido = min(60, ((int(t * 3) + 1) // 2) * 20)
        clavo(d, 680, 1420, hundido)
        pegar(img, MIEDO if golpe else ORGULLO, 400, BASE, S)
        hx, hy = (680, 1260 + hundido) if golpe else (640, 1120)
        d.line([535, 1300, hx, hy], fill=(0, 0, 0), width=60)  # ala que agarra la mancuerna
        d.line([535, 1300, hx, hy], fill=P.CREMA, width=44)
        mancuerna(d, hx, hy, "", 0.9, color=VERDE)
        if golpe and t > 0.2:
            cartel(d, 830, 1150, "¡TOC!", P.ROJO)
        texto(img, "Así NO…", Y + 100, tam=64)
    else:
        curl(img, d, (t * 2.2) % 1 < 0.5, "martillo", VERDE)
        texto(img, "Palma hacia DENTRO", Y + 100, tam=64)
        if t > 3.3:
            cartel(d, 480, Y + 260, "Trabaja más: braquial", GRIS)
            cartel(d, 480, Y + 375, "y ANTEBRAZO", GRIS)
    return flash(img, i)


def brazo_corte(d, t):
    """Dibujo del brazo: el braquial (verde) está debajo del bíceps (azul) y lo empuja."""
    sube = min(1, max(0, (t - 0.8) / 1.0))
    cx, cy = 480, 1000
    d.rounded_rectangle([cx - 330, cy - 40, cx + 330, cy + 140], 80, fill=P.CREMA, outline=(0, 0, 0), width=8)
    d.ellipse([cx - 230, cy - 30 - 30 * sube, cx + 230, cy + 110], fill=(110, 200, 120),
              outline=(0, 0, 0), width=6)  # braquial
    by = cy - 70 - 60 * sube
    d.ellipse([cx - 250, by - 110, cx + 250, by + 90], fill=(90, 160, 240), outline=(0, 0, 0), width=6)  # bíceps
    d.text((cx, by - 10), "BÍCEPS", font=fuente(54), fill="white", anchor="mm", stroke_width=5,
           stroke_fill=(0, 0, 0))
    d.text((cx, cy + 75), "BRAQUIAL", font=fuente(44), fill="white", anchor="mm", stroke_width=5,
           stroke_fill=(0, 0, 0))
    if sube > 0:  # flechas hacia arriba
        for x in (cx - 300, cx + 300):
            d.line([x, cy + 40, x, cy - 120], fill=P.AMARILLO, width=14)
            d.polygon([(x - 30, cy - 110), (x + 30, cy - 110), (x, cy - 160)], fill=P.AMARILLO)


def escena4(i):  # pero entonces… el braquial está debajo y empuja el bíceps
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    texto(img, "El truco:", Y - 10, tam=74, color=P.AMARILLO)
    texto(img, "el braquial está DEBAJO del bíceps", Y + 85, tam=60)
    brazo_corte(d, t)
    if t > 2.0:
        cartel(d, 480, 1330, "Lo empuja: brazo más ANCHO", VERDE)
    return flash(img, i)


def escena5(i):  # respuesta: LOS DOS + pregunta encima. Bucle: vuelven A / B
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    arriba = (t * 2) % 1 < 0.5 and t < 2.6
    pj = (CHETADO, ORGULLO) if t > 1.0 else (FLEX, ORGULLO)
    pegar(img, pj[0] if arriba else pj[1], CX, BASE, S)
    (x1, y1), (x2, y2) = manos(CX, BASE, S, arriba)
    mancuerna_h(d, x1, y1, 0.9, AZUL)  # una mano normal
    mancuerna(d, x2, y2, "", 0.9, color=VERDE)  # otra mano martillo
    cartel(d, 480, Y + 20, "Respuesta: ¡LOS DOS!", P.ROJO)
    if t > 0.8:
        texto(img, "Bíceps + braquial = brazo completo", Y + 100, tam=56)
    if t > 1.8:
        texto(img, "¿Cuál haces tú?", Y + 250, tam=74, color=P.AMARILLO)
    if t > 2.6:  # bucle: vuelven los carteles del principio
        apuesta(d, 2, y=Y + 430)
    return flash(img, i)


# Cortes en las pausas de la voz (segundos ya a 1,25x). Fin de la voz: ~18,4 s.
CORTES = [0, 3.25, 6.55, 11.45, 15.05, 18.9]
FUNCIONES = [escena1, escena2, escena3, escena4, escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]
TOCS = [CORTES[2] + k / 3 + 0.05 for k in (1, 3, 5, 7)]  # golpes del clavo (s del vídeo)


def audio(total, ruta):
    """Ritmo propio + «toc» seco hecho con ffmpeg en cada martillazo."""
    ritmo(total, "tmp_ritmo.wav")
    expr = "0.7*sin(2*PI*(900*t))*exp(-40*t)+0.4*(random(0)*2-1)*exp(-60*t)"
    entradas = ["-i", "tmp_ritmo.wav"]
    etiquetas = [f"[0:a]volume=0.18[r]"]
    for k, b in enumerate(TOCS):
        entradas += ["-f", "lavfi", "-t", "0.3", "-i", f"aevalsrc={expr}:s=44100"]
        etiquetas.append(f"[{k + 1}:a]adelay={int(b * 1000)}|{int(b * 1000)},volume=0.45,apad[b{k}]")
    mezcla = "[r]" + "".join(f"[b{k}]" for k in range(len(TOCS)))
    filtro = ";".join(etiquetas) + f";{mezcla}amix=inputs={len(TOCS) + 1}:duration=first:normalize=0," \
                                   "alimiter=limit=0.95[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *entradas, "-filter_complex", filtro,
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.85)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        ESCENAS[2][0](int(0.4 * FPS)).convert("RGB").save("prueba/3a.png")
        ESCENAS[4][0](int(2.5 * FPS)).convert("RGB").save("prueba/5a.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    audio(total, "tmp_fondo.wav")
    # voz acelerada (mismo tono) + ritmo bajito y «toc» de fondo
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", AUDIO, "-i", "tmp_fondo.wav", "-filter_complex",
                    f"[0:a]atempo={VEL},volume=1.6,apad[v];[1:a]volume=1.0[r];"
                    "[v][r]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-ac", "2", "-t", str(total), "tmp_audio.wav"], check=True)
    os.remove("tmp_fondo.wav")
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
