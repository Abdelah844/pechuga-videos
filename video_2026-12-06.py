# Vídeo 2026-12-06: "Pechuga pasa 1 hora en el gym… ¿cuánto entrena de verdad?" (CON voz). Tipo: situación.
# Voz: ElevenLabs "Antonio", generada por el dueño -> audio/2026-12-06.mp3 (23,2 s, acelerada a 1,25x = 18,5 s).
# Calendario: «Pechuga responde #1». No se pudieron leer comentarios (vidIQ: 1 crédito, leer cuesta 5),
# así que, como dice la tarea, se hace una situación del gym: Pechuga y el espejo.
# Formato «Adivina»: 3 opciones al principio, la respuesta (absurda) al final.
#   python3 video_2026-12-06.py prueba   -> guarda una imagen por escena en prueba/
#   python3 video_2026-12-06.py          -> crea videos/2026-12-06.mp4 (voz + ritmo bajito)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H, FPS
from importlib import import_module

v29 = import_module("video_2026-11-29")  # cartel, flash, mancuerna, manos y el ritmo
cartel, flash, ritmo, mancuerna, manos = v29.cartel, v29.flash, v29.ritmo, v29.mancuerna, v29.manos

SALIDA = "videos/2026-12-06.mp4"
AUDIO = "audio/2026-12-06.mp3"
VEL = 1.25  # aceleración de la voz
Y = 330
AZUL = (40, 120, 220)
VERDE = (60, 160, 70)
GRIS = (200, 200, 210)
CX, BASE, S = 650, 1640, 0.78   # Pechuga, a la derecha del espejo
ESPEJO = (50, 720, 390, 1470)   # x0, y0, x1, y1

NORMAL = P.dibujar()
MIEDO = P.dibujar(cara="miedo")
ORGULLO = P.dibujar(cara="orgulloso")
FLEX = P.dibujar(cara="orgulloso", brazos="arriba")
# en el espejo se ve con el pecho más grande (el espejo «le favorece»)
REFLEJO = P.dibujar(pecho=1.4, cara="orgulloso", brazos="arriba").transpose(Image.FLIP_LEFT_RIGHT)
REFLEJO_NORMAL = P.dibujar(pecho=1.4).transpose(Image.FLIP_LEFT_RIGHT)


def espejo(img, reflejo=None, vaho=0.0, limpio=0):
    """Espejo de pared. reflejo = imagen de Pechuga dentro; vaho = 0..1 (empañado)."""
    x0, y0, x1, y1 = ESPEJO
    d = ImageDraw.Draw(img)
    d.rectangle([x0 - 14, y0 - 14, x1 + 14, y1 + 14], fill=(150, 110, 60), outline=(0, 0, 0), width=7)
    d.rectangle([x0, y0, x1, y1], fill=(170, 205, 225))
    dentro = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    if reflejo is not None:
        pegar(dentro, reflejo, (x1 - x0) / 2, y1 - y0 - 20, 0.5)
    img.paste(dentro, (x0, y0), dentro)
    # brillos del cristal
    d.line([x0 + 40, y0 + 120, x0 + 120, y0 + 40], fill="white", width=10)
    d.line([x0 + 40, y0 + 200, x0 + 200, y0 + 40], fill="white", width=6)
    if vaho > 0:
        capa = Image.new("RGBA", (x1 - x0, y1 - y0), (235, 240, 245, int(235 * vaho)))
        if limpio:  # franja limpiada con el ala
            ImageDraw.Draw(capa).rectangle([0, 330, limpio, 470], fill=(0, 0, 0, 0))
        img.paste(capa, (x0, y0), capa)


def minuto(d, n, y=600):
    cartel(d, CX + 40, y, f"MINUTO {n}", (90, 90, 100))


def contador_espejo(d, n, y=1550):
    cartel(d, 400, y, f"Miradas al espejo: {n}", P.ROJO)


def escena1(i):  # gancho: 1 hora en el gym. Adivina cuánto entrena de verdad (A, B o C)
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    espejo(img, REFLEJO_NORMAL)
    bob = 10 * abs(math.sin(t * 7))
    pegar(img, NORMAL, CX, BASE - bob, S)
    texto(img, "1 hora en el gym…", Y, tam=84)
    texto(img, "¿Cuántos minutos ENTRENA?", Y + 115, tam=60, color=P.AMARILLO)
    ops = [("A) 60", AZUL), ("B) 30", VERDE), ("C) 10", P.ROJO)]
    for k, (txt, col) in enumerate(ops):
        if k == 0 or t > (3.9 if k == 1 else 4.4):  # B y C cuando la voz las dice;  # la A ya sale en el fotograma 0 (portada)
            cartel(d, 230 + k * 280, 650, txt, col)
    return flash(img, i)


def escena2(i):  # minuto 1: pasa por el espejo… y se para
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    para = t > 2.7
    espejo(img, REFLEJO if para else REFLEJO_NORMAL)
    x = CX + (0 if para else 160 * (1 - t / 2.7))  # llega andando
    pegar(img, FLEX if para else NORMAL, x, BASE - (0 if para else 10 * abs(math.sin(t * 9))), S)
    texto(img, "Pasa por el espejo…", Y, tam=70)
    if para:
        z = 1 + 0.25 * math.exp(-(t - 1.3) * 8)
        d.text((W / 2, Y + 140), "…y se para", font=fuente(int(80 * z)), fill=P.AMARILLO, anchor="mm",
               stroke_width=8, stroke_fill=(0, 0, 0))
        contador_espejo(d, 1)
    minuto(d, 1)
    return flash(img, i)


def escena3(i):  # entre serie y serie: 1 repetición, 10 miradas
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    golpe = int(t / 0.5)          # cambia cada 0,5 s, al ritmo
    entrena = golpe % 2 == 0
    espejo(img, None if entrena else REFLEJO)
    if entrena:
        pegar(img, MIEDO, CX, BASE, S)
        for k, (x, y) in enumerate(manos(CX, BASE, S, False)):
            mancuerna(d, x, y - 40 * abs(math.sin(t * 12)), "10 kg" if k == 1 else "", 0.8, lado=1)
        texto(img, "1 repetición…", Y, tam=84)
    else:
        pegar(img, FLEX, CX, BASE, S)
        texto(img, "…10 miradas", Y, tam=84, color=P.AMARILLO)
    minuto(d, 1 + int(t * 11))
    contador_espejo(d, 1 + int(t * 14))
    return flash(img, i)


def escena4(i):  # pero entonces… el espejo se empaña
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    vaho = min(1, t / 1.6)
    limpio = int(340 * min(1, (t - 2.4) / 0.7)) if t > 2.4 else 0
    espejo(img, REFLEJO, vaho, limpio)
    tiembla = 9 * math.sin(t * 45) if t > 2.0 else 0
    pegar(img, MIEDO, CX + tiembla, BASE, S)
    texto(img, "Pero entonces…", Y, tam=80, color=GRIS)
    if t > 2.0:
        texto(img, "¡NO VEO MI PECHUGA!", Y + 110, tam=64, color=P.ROJO)
        for k, (x, y) in enumerate([(560, 760), (880, 820)]):
            gota(d, x, y + ((t * 300) + k * 140) % 240)
    minuto(d, 52, 660)
    return flash(img, i)


def escena5(i):  # respuesta: 4 minutos (ni la C) + pregunta, y vuelve al espejo (bucle)
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    espejo(img, REFLEJO)
    pegar(img, FLEX, CX + 4 * math.sin(t * 6), BASE, S)
    texto(img, "Respuesta:", Y - 10, tam=70, color=GRIS)
    z = 1 + 0.3 * math.exp(-max(0, t - 0.9) * 7)
    if t > 0.9:
        d.text((W / 2, Y + 140), "4 MINUTOS", font=fuente(int(110 * z)), fill=P.AMARILLO, anchor="mm",
               stroke_width=10, stroke_fill=P.ROJO)
    # barras: espejo vs. entrenar
    if t > 1.2:
        k = min(1, (t - 1.2) / 0.6)
        d.rectangle([140, 600, 140 + int(700 * k), 660], fill=P.ROJO, outline=(0, 0, 0), width=5)
        d.text((150, 570), "Espejo: 56 min", font=fuente(46), fill="white", anchor="ls",
               stroke_width=5, stroke_fill=(0, 0, 0))
        d.rectangle([140, 730, 140 + int(50 * k), 790], fill=VERDE, outline=(0, 0, 0), width=5)
        d.text((150, 718), "Entrenar: 4 min", font=fuente(46), fill="white", anchor="ls",
               stroke_width=5, stroke_fill=(0, 0, 0))
    if t > 1.9:
        texto(img, "¿Acertaste? ¿A, B o C?", 860, tam=64)
    return flash(img, i)


# Cortes en las pausas entre frases de la voz (segundos del audio original / 1,25)
CORTES = [0, 6.2, 10.5, 14.45, 18.55, 23.17]
CORTES = [c / VEL for c in CORTES]
FUNCIONES = [escena1, escena2, escena3, escena4, escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.85)).convert("RGB").save(f"prueba/{n + 1}.png")
        ESCENAS[0][0](0).convert("RGB").save("prueba/portada.png")
        sys.exit()
    os.makedirs("videos", exist_ok=True)
    total = CORTES[-1] + 0.3
    ritmo(total, "tmp_ritmo.wav")
    # voz acelerada (mismo tono) + ritmo bajito de fondo
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", AUDIO, "-i", "tmp_ritmo.wav", "-filter_complex",
                    f"[0:a]atempo={VEL},volume=1.6,apad[v];[1:a]volume=0.18[r];"
                    "[v][r]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-t", str(total), "tmp_mezcla.wav"], check=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "tmp_mezcla.wav",
                          "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", SALIDA],
                         stdin=subprocess.PIPE)
    n_total = int(total * FPS)
    n = 0
    for k, (fn, dur) in enumerate(ESCENAS):
        frames = int(round(CORTES[k + 1] * FPS)) - int(round(CORTES[k] * FPS))
        if k == len(ESCENAS) - 1:
            frames = n_total - n
        for i in range(frames):
            p.stdin.write(fn(i).convert("RGB").tobytes())
            n += 1
    p.stdin.close()
    p.wait()
    for f in ("tmp_ritmo.wav", "tmp_mezcla.wav"):
        os.remove(f)
    print("hecho:", SALIDA)
