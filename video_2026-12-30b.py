# Vídeo 2026-12-30 (versión b): "3 errores de principiante en el gym (Parte 1)", 25-30 s y más gracioso
# (pedido del dueño el 30 dic: vídeos de 25-30 s que entretengan). Reutiliza los dibujos de video_2026-12-30.py.
# 6 escenas, una frase de voz por escena (guion para ElevenLabs «Antonio»):
#   1. Si empiezas en el gym, mira esto. Tres errores… y Pechuga los comete todos.
#   2. Uno: copiar la rutina de un culturista. ¡Desmayado en el calentamiento! Empieza sencillo: tres días, cuerpo entero.
#   3. Dos: cambiar de rutina cada semana. Ya no sabe ni dónde está. Dale unas ocho semanas a la misma.
#   4. Tres: no apuntar los pesos. «¿Doscientos kilos? Seguro.»
#   5. ¡Pum! Apunta pesos y repeticiones, y sabrás si mejoras.
#   6. ¿Cuál has cometido tú? ¿Uno, dos o tres? Parte dos, en el próximo vídeo.
#   python3 video_2026-12-30b.py prueba  -> imágenes de prueba en prueba/
#   python3 video_2026-12-30b.py         -> videos/2026-12-30b.mp4 (sin voz, ritmo a 0,5 + efectos)
#   python3 video_2026-12-30b.py voz     -> videos/2026-12-30c.mp4 con audio/2026-12-30.mp3 a 1,45x (29,6 s)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

b = import_module("video_2026-12-30")
cartel, flash, ritmo = b.cartel, b.flash, b.ritmo
contador, hoja, libreta, barra, estrellas = b.contador, b.hoja, b.libreta, b.barra, b.estrellas
AZUL, VERDE, MORADO, Y, BASE = b.AZUL, b.VERDE, b.MORADO, b.Y, b.BASE
FLEX, ORGULLO, MIEDO, NORMAL = b.FLEX, b.ORGULLO, b.MIEDO, b.NORMAL

SALIDA = "videos/2026-12-30b.mp4"
VOL_RITMO = 0.5

# Momentos (segundos dentro de cada escena). Se ajustan a la voz en modo «voz».
T = dict(todos1=1.6, sello1=2.6, cae2=1.8, consejo2=3.0, mareo3=1.2, donde3=2.2, consejo3=3.4,
         carga4=1.0, consejo5=1.2, alfombra5=2.6, preg6=0.3, bucle6=2.8)


def gafas(d, cx, cy):
    for s in (-1, 1):
        d.rounded_rectangle([cx + s * 85 - 62, cy - 35, cx + s * 85 + 62, cy + 35], 18, fill=(20, 20, 25))
    d.line([cx - 25, cy - 10, cx + 25, cy - 10], fill=(20, 20, 25), width=10)


def interrogantes(d, t, cx=540, cy=900):
    for k in range(3):
        x = cx - 220 + k * 220
        y = cy - 30 * abs(math.sin(t * 4 + k))
        d.text((x, y), "?", font=fuente(110), fill=P.AMARILLO, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))


def escena1(i):  # gancho: se cree el rey del gym… «los comete TODOS»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    pegar(img, FLEX if t < T["sello1"] else MIEDO, 540, BASE - 10 * abs(math.sin(t * 6)), 0.85)
    if t < T["sello1"]:
        gafas(d, 540, 1650 - 0.85 * 900 + 0.85 * 262 - 10 * abs(math.sin(t * 6)))
    texto(img, "Si empiezas en el gym, mira esto", Y - 160, tam=62, color=P.AMARILLO)
    cartel(d, 540, Y + 40, "3 errores de principiante", P.ROJO)
    if t > T["todos1"]:
        cartel(d, 540, Y + 160, "Pechuga los comete…", MORADO)
    if t > T["sello1"]:
        texto(img, "¡TODOS!", 620, tam=130, color=P.ROJO)
    return flash(img, i)


def escena2(i):  # error 1: rutina de culturista → desmayado en el calentamiento
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 1)
    texto(img, "Copiar la rutina de un culturista", Y - 160, tam=60, color=P.AMARILLO)
    lineas = ["6 días", "2 horas", "30 series", "¡Fácil!"]
    if t < T["cae2"]:
        pegar(img, ORGULLO if t < 1.0 else MIEDO, 330, BASE, 0.8)
        hoja(d, 760, 1150, "MR. OLIMPIA", lineas)
        if t > 1.0:
            texto(img, "Calentamiento: serie 1 de 30", Y + 10, tam=52)
    else:
        pegar(img, MIEDO.rotate(90, expand=True), 380, 1640, 0.75)
        estrellas(d, 170, 1290, t)
        hoja(d, 870, 1400, "MR. OLIMPIA", lineas)
        if t < T["consejo2"]:
            texto(img, "¡Desmayado en el CALENTAMIENTO!", Y + 10, tam=56, color=P.ROJO)
        else:
            cartel(d, 540, Y + 60, "Empieza sencillo:", VERDE)
            cartel(d, 540, Y + 175, "3 días, cuerpo entero", VERDE)
    return flash(img, i)


RUTINAS = ["RUTINA A", "RUTINA B", "RUTINA C", "RUTINA D", "RUTINA E", "RUTINA F", "RUTINA G"]
COLORES = [(255, 255, 250), (255, 240, 200), (220, 240, 255), (230, 255, 220), (255, 225, 235),
           (240, 230, 255), (255, 250, 210)]


def escena3(i):  # error 2: cambiar de rutina cada semana → no sabe ni dónde está
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 2)
    texto(img, "Cambiar de rutina cada semana", Y - 160, tam=60, color=P.AMARILLO)
    k = min(int(max(0, t - T.get("rut3", 0)) / 0.3), len(RUTINAS) - 1)
    giro = 0 if t < T["mareo3"] else 18 * math.sin(t * 9)
    pj = (NORMAL if t < T["mareo3"] else MIEDO).rotate(giro, expand=True, resample=Image.BICUBIC)
    pegar(img, pj, 330, BASE + 40, 0.8)
    if t < T["consejo3"]:
        hoja(d, 770, 1150, RUTINAS[k], [f"Semana {k + 1}", "¿Y ahora", "qué toca?"], COLORES[k])
    if T["mareo3"] < t:
        for n in range(3):  # pajaritos mareados
            a = t * 6 + n * 2.1
            d.text((330 + 150 * math.cos(a), 760 + 35 * math.sin(a)), "♪", font=fuente(56),
                   fill="white", anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    if T["donde3"] < t < T["consejo3"]:
        texto(img, "«¿Esto es el gym o el súper?»", Y + 10, tam=56)
    if t >= T["consejo3"]:
        hoja(d, 770, 1150, "RUTINA A", ["Semana 1", "Semana 2", "… Semana 8"], COLORES[0])
        cartel(d, 540, Y + 60, "Dale unas 8 semanas", VERDE)
        cartel(d, 540, Y + 175, "a la misma rutina", VERDE)
    return flash(img, i)


def escena4(i):  # error 3: no apuntar pesos → carga 200 kg «seguro»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    texto(img, "No apuntar los pesos", Y - 160, tam=66, color=P.AMARILLO)
    if t < T["carga4"]:
        pegar(img, NORMAL, 540, BASE, 0.8)
        texto(img, "«¿Cuánto levanté la semana pasada?»", Y + 0, tam=56)
        interrogantes(d, t, cy=700)
    else:
        n = min(4, 1 + int((t - T["carga4"]) / 0.45))
        pegar(img, ORGULLO, 540, BASE, 0.8)
        barra(d, 540, 930, discos=n)
        kg = [60, 100, 150, 200][n - 1]
        d.text((540, 740), f"{kg} kg", font=fuente(64), fill="white", anchor="mm", stroke_width=6,
               stroke_fill=(0, 0, 0))
        texto(img, "«¿200 kg? Seguro»" if n == 4 else "«Más… más…»", Y + 0, tam=60)
    return flash(img, i)


def escena5(i):  # ¡PUM! + consejo + modo alfombra
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    alto = 300 if t < T["alfombra5"] else 120
    aplast = P.dibujar(cara="miedo").resize((700 if t < T["alfombra5"] else 900, alto))
    pegar(img, aplast, 540, BASE, 0.8)
    tem = 14 * math.sin(t * 50) * max(0, 1 - t * 2)
    barra(d, 540 + tem, BASE - alto * 0.8 - 10, discos=4)
    if t < 0.7:
        texto(img, "¡PUM!", 1000, tam=140, color=P.ROJO)
    if t > T["consejo5"]:
        cartel(d, 540, Y - 60, "Apunta pesos y repeticiones", VERDE)
        cartel(d, 540, Y + 55, "Así sabes si mejoras", VERDE)
    if t > T["alfombra5"]:
        cartel(d, 540, Y + 190, "Pechuga, modo ALFOMBRA", MORADO)
    return flash(img, i)


def escena6(i):  # pregunta + parte 2 + bucle
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    if t < T["bucle6"]:
        pegar(img, MIEDO, 330, BASE, 0.8)
        libreta(d, 760, 1200)
        texto(img, "«Vale… me compro una libreta»", Y - 160, tam=54, color=P.AMARILLO)
    else:
        pegar(img, ORGULLO, 330, BASE - 10 * abs(math.sin(t * 6)), 0.8)
        hoja(d, 770, 1150, "RUTINA H", ["¡NUEVA!", "6 días", "2 horas"], (255, 250, 210))
        texto(img, "«El lunes, rutina NUEVA…»", Y - 160, tam=58, color=P.AMARILLO)
    if t > T["preg6"]:
        cartel(d, 540, Y + 30, "¿Cuál has cometido tú?", AZUL)
        cartel(d, 540, Y + 145, "¿1, 2 o 3?", MORADO)
        cartel(d, 540, Y + 260, "Parte 2 en el próximo vídeo", P.ROJO)
    return flash(img, i)


ESCENAS = [(escena1, 4.0), (escena2, 5.4), (escena3, 5.4), (escena4, 3.4), (escena5, 4.4), (escena6, 4.6)]


def audio(total, ruta):
    """Ritmo propio + «pum» (sello, desmayo, discos, aplastón) + «ding» en la pregunta. Todo con ffmpeg."""
    ritmo(total, "tmp_ritmo.wav")
    ding = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    pum = "0.9*sin(2*PI*(55+120*exp(-t*25))*t)*exp(-t*9)"
    ini = [sum(dur for _, dur in ESCENAS[:k]) for k in range(len(ESCENAS))]
    golpes = [ini[0] + T["sello1"], ini[1] + T["cae2"]] + \
             [ini[3] + T["carga4"] + 0.45 * k for k in range(4)] + [ini[4]]
    golpes = [g for g in golpes if g < total - 0.3]
    md = int((ini[5] + T["preg6"]) * 1000)
    ent = ["-i", "tmp_ritmo.wav", "-f", "lavfi", "-t", "0.8", "-i", f"aevalsrc={ding}:s=44100"]
    filtro = f"[0:a]volume={VOL_RITMO}[r];[1:a]adelay={md}|{md},volume=0.8,apad[b];"
    etiquetas = "[r][b]"
    for k, g in enumerate(golpes):
        ent += ["-f", "lavfi", "-t", "0.6", "-i", f"aevalsrc={pum}:s=44100"]
        ms = int(g * 1000)
        vol = 1.0 if k in (0, 1, len(golpes) - 1) else 0.5
        filtro += f"[{k + 2}:a]adelay={ms}|{ms},volume={vol},apad[p{k}];"
        etiquetas += f"[p{k}]"
    filtro += f"{etiquetas}amix=inputs={len(golpes) + 2}:duration=first:normalize=0,alimiter=limit=0.95[a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ent, "-filter_complex", filtro,
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        tiempos = {1: [0, 3.0], 2: [1.3, 2.2, 4.0], 3: [0.5, 2.8, 4.5], 4: [0.5, 2.6], 5: [0.3, 3.5], 6: [1.0, 3.5]}
        for n, (fn, _) in enumerate(ESCENAS, 1):
            for ts in tiempos[n]:
                fn(int(ts * FPS)).convert("RGB").save(f"prueba/{n}_{ts}.png")
        sys.exit()
    VOZ = None
    if len(sys.argv) > 1 and sys.argv[1] == "voz":
        # Voz de ElevenLabs «Antonio» (del dueño), 42,5 s, acelerada a 1,45x -> unos 29,5 s.
        # Inicio de cada frase en el audio original (transcripción de vidIQ con tiempos por palabra).
        SALIDA, VOZ, VOL_RITMO = "videos/2026-12-30c.mp4", "audio/2026-12-30.mp3", 0.2
        VEL = 1.45
        cortes = [0, 6.62, 17.58, 27.04, 32.78, 36.70, 42.47]
        dur = [(cortes[k + 1] - cortes[k]) / VEL for k in range(6)]
        dur[-1] += 0.3
        ESCENAS = [(f, d) for (f, _), d in zip(ESCENAS, dur)]
        r = lambda seg, ini: (seg - ini) / VEL  # segundo del audio -> segundo dentro de la escena
        T.update(todos1=r(3.98, 0), sello1=r(5.44, 0), cae2=r(11.94, 6.62), consejo2=r(13.74, 6.62),
                 rut3=r(20.38, 17.58), mareo3=r(21.38, 17.58), donde3=r(23.22, 17.58),
                 consejo3=r(24.80, 17.58), carga4=r(29.18, 27.04), consejo5=r(33.86, 32.78),
                 alfombra5=1.9, preg6=0.2, bucle6=r(40.26, 36.70))
    os.makedirs("videos", exist_ok=True)
    total = sum(d for _, d in ESCENAS)
    audio(total, "tmp_audio.wav")
    if VOZ:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_audio.wav", "-i", VOZ,
                        "-filter_complex", f"[1:a]atempo={VEL},aresample=44100[v];"
                        "[0:a][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                        "-map", "[a]", "-ac", "2", "tmp_audio2.wav"], check=True)
        os.replace("tmp_audio2.wav", "tmp_audio.wav")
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
    print("hecho:", SALIDA, round(total, 1), "s")
