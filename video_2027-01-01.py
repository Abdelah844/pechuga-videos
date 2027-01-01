# Vídeo 2027-01-01: "3 errores de principiante (Parte 2)" — SIN voz (solo 13 créditos de vidIQ; la voz pide 30).
# Tipo: enseñar. Del calendario: fila del 20 dic (la más antigua sin hacer y continuación prometida de la Parte 1;
# no hay fecha especial con fila antes del próximo vídeo, lunes 4 ene).
# 6 escenas, 25-30 s, lista con contador 1/3-3/3 (el más gracioso el último) y muchos gags.
# Guion de voz (una frase por escena, por si el dueño la hace GRATIS en ElevenLabs «Antonio»):
#   1. La parte dos que pediste. Tres errores más… y Pechuga, otra vez, los comete todos.
#   2. Uno: dormir poco. «Un vídeo más»… y al día siguiente se duerme en la serie. Duerme siete a nueve horas.
#   3. Dos: poca proteína. Se desinfla. Unos uno coma seis gramos por kilo al día: huevos, legumbres, pescado, pollo… ¿Pollo?
#   4. Tres: compararte con otros. Él lleva cinco años; tú, dos semanas.
#   5. Compárate con tu yo del mes pasado. «¡Soy un crack!»… pero sigues sin hacer pierna.
#   6. ¿Cuál cometes tú? ¿Uno, dos o tres?
# Fuentes: vitonica.com (1,6 g de proteína por kilo para ganar músculo) e infobae.com (dormir 7-9 h para recuperar).
#   python3 video_2027-01-01.py prueba  -> imágenes de prueba en prueba/
#   python3 video_2027-01-01.py         -> videos/2027-01-01.mp4 (ritmo propio a 0,5 + «pum» + «ding»)
import math, os, subprocess, sys
from PIL import Image, ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, fuente, W, H, FPS
from importlib import import_module

b = import_module("video_2026-12-30")
b2 = import_module("video_2026-12-30b")
cartel, flash, ritmo, contador, estrellas = b.cartel, b.flash, b.ritmo, b.contador, b.estrellas
AZUL, VERDE, MORADO, Y, BASE = b.AZUL, b.VERDE, b.MORADO, b.Y, b.BASE
FLEX, ORGULLO, MIEDO, NORMAL = b.FLEX, b.ORGULLO, b.MIEDO, b.NORMAL
gafas = b2.gafas

SALIDA = "videos/2027-01-01.mp4"
VOL_RITMO = 0.5

NOCHE = Image.blend(FONDO, Image.new("RGB", (W, H), (8, 12, 40)), 0.65)
RIVAL = P.dibujar(pecho=1.5, cara="orgulloso", brazos="arriba")
DESINFLA = [P.dibujar(pecho=p, cara="miedo") for p in (1.0, 0.85, 0.7, 0.55)]
PEQUE = P.dibujar(pecho=0.8)

# momentos (segundos dentro de cada escena)
T = dict(otra1=1.4, todos1=2.4, dia2=2.2, consejo2=3.6, fss3=1.0, consejo3=2.8, pollo3=4.4,
         encoge4=1.4, crack5=1.0, pum5=2.6, preg6=0.3)


def luna(d):
    d.ellipse([120, 560, 240, 680], fill=(250, 240, 190))
    d.ellipse([155, 545, 275, 665], fill=(20, 26, 60))
    for x, y in ((330, 600), (460, 700), (820, 620), (700, 740)):
        d.text((x, y), "✦", font=fuente(34), fill=(250, 240, 190), anchor="mm")


def cama(img, d, t, frase, yf=Y + 10):
    """Pechuga en la cama con el móvil a las tantas."""
    luna(d)
    d.rounded_rectangle([250, 1120, 830, 1260], 40, fill=(240, 240, 250), outline=(0, 0, 0), width=7)  # almohada
    pegar(img, NORMAL, 540, 1720, 0.8)
    d.rounded_rectangle([130, 1300, 950, 1600], 30, fill=(70, 90, 170), outline=(0, 0, 0), width=8)  # manta
    for k in range(4):
        d.line([170, 1360 + k * 60, 910, 1360 + k * 60], fill=(95, 115, 195), width=10)
    # móvil que brilla en la cara
    d.rounded_rectangle([690, 1140, 770, 1290], 14, fill=(150, 200, 255), outline=(0, 0, 0), width=6)
    reloj = "03:47" if int(t * 2) % 2 == 0 else "03:47 "
    d.rounded_rectangle([370, 760, 710, 880], 20, fill=(20, 20, 25), outline=(0, 0, 0), width=6)
    d.text((540, 820), reloj.strip(), font=fuente(80), fill=(255, 60, 60), anchor="mm")
    texto(img, frase, yf, tam=56)


def escena1(i):  # gancho: la Parte 2… y vuelve a cometerlos TODOS
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    bote = 10 * abs(math.sin(t * 6))
    pegar(img, FLEX if t < T["todos1"] else MIEDO, 540, BASE - bote, 0.85)
    if t < T["todos1"]:
        gafas(d, 540, 1650 - 0.85 * 900 + 0.85 * 262 - bote)
    texto(img, "La Parte 2 que pediste", Y - 160, tam=66, color=P.AMARILLO)
    cartel(d, 540, Y + 40, "3 errores MÁS de principiante", P.ROJO)
    if t > T["otra1"]:
        cartel(d, 540, Y + 160, "Pechuga, otra vez…", MORADO)
    if t > T["todos1"]:
        texto(img, "¡TODOS!", 620, tam=130, color=P.ROJO)
    return flash(img, i)


def escena2(i):  # 1/3 dormir poco → se duerme en la serie
    t = i / FPS
    if t < T["dia2"]:
        img = NOCHE.copy()
        d = ImageDraw.Draw(img)
        cama(img, d, t, "«Un vídeo más y me duermo…»")
    else:
        img = FONDO.copy()
        d = ImageDraw.Draw(img)
        giro = 12 * math.sin(t * 3)
        pj = ORGULLO.rotate(giro, expand=True, resample=Image.BICUBIC)
        pegar(img, pj, 540, BASE, 0.8)
        b.barra(d, 540 + 30 * math.sin(t * 3), 1215, discos=1, ancho=330)
        for k in range(3):  # Zzz
            zt = (t * 1.5 + k / 3) % 1
            d.text((760 + 60 * zt, 820 - 200 * zt), "Z", font=fuente(int(50 + 40 * zt)), fill="white",
                   anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
        if t < T["consejo2"]:
            texto(img, "Al día siguiente: serie 1… Zzz", Y + 10, tam=56, color=P.AMARILLO)
        else:
            cartel(d, 540, Y + 60, "Duerme 7-9 horas", VERDE)
            cartel(d, 540, Y + 175, "El músculo crece descansando", VERDE)
    contador(d, 1)
    texto(img, "Dormir poco", Y - 160, tam=70, color=P.AMARILLO)
    return flash(img, i)


def plato(d, x, y):
    d.ellipse([x - 170, y - 50, x + 170, y + 50], fill="white", outline=(0, 0, 0), width=7)
    d.ellipse([x - 120, y - 30, x + 120, y + 30], outline=(200, 200, 200), width=4)
    d.ellipse([x - 28, y - 18, x + 28, y + 12], fill=(200, 150, 80), outline=(0, 0, 0), width=4)  # 1 galleta


def escena3(i):  # 2/3 poca proteína → se desinfla; consejo; «¡¿POLLO?!»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 2)
    texto(img, "Comer poca proteína", Y - 160, tam=66, color=P.AMARILLO)
    if t < T["fss3"]:
        pegar(img, NORMAL, 330, BASE, 0.8)
        plato(d, 770, 1200)
        texto(img, "«Hoy he comido… una galleta»", Y + 10, tam=56)
    elif t < T["consejo3"]:
        k = min(3, int((t - T["fss3"]) / 0.4))
        pegar(img, DESINFLA[k], 330, BASE, 0.8)
        plato(d, 770, 1200)
        texto(img, "¡Se DESINFLA!", Y + 10, tam=80, color=P.ROJO)
        d.text((560, 900), "fsssss", font=fuente(60), fill="white", anchor="mm", stroke_width=5,
               stroke_fill=(0, 0, 0))
    elif t < T["pollo3"]:
        pegar(img, DESINFLA[3], 330, BASE, 0.8)
        cartel(d, 540, Y + 40, "Unos 1,6 g por kilo al día", VERDE)
        cartel(d, 540, Y + 155, "Huevos, legumbres, pescado,", VERDE)
        cartel(d, 540, Y + 265, "pollo…", VERDE)
    else:
        sacude = 12 * math.sin(t * 60)
        pegar(img, MIEDO, 540 + sacude, BASE, 0.9)
        texto(img, "¡¿POLLO?!", 560, tam=150, color=P.ROJO)
        for s in (-1, 1):  # gotas de sudor
            d.ellipse([540 + s * 260 - 18, 1050, 540 + s * 260 + 18, 1100], fill=(120, 200, 255),
                      outline=(0, 0, 0), width=4)
    return flash(img, i)


def escena4(i):  # 3/3 compararse con otros → Pechuga encoge
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    contador(d, 3)
    texto(img, "Compararte con otros", Y - 160, tam=66, color=P.AMARILLO)
    pegar(img, RIVAL, 700, BASE, 1.0)
    d.rounded_rectangle([520, 650, 880, 730], 20, fill=(20, 20, 25), outline=(0, 0, 0), width=5)
    d.text((700, 690), "5 AÑOS entrenando", font=fuente(36), fill="white", anchor="mm")
    esc = 0.7 if t < T["encoge4"] else max(0.42, 0.7 - (t - T["encoge4"]) * 0.25)
    pegar(img, ORGULLO if t < T["encoge4"] else MIEDO, 220, BASE, esc)
    d.rounded_rectangle([90, 1650 - 900 * esc - 100, 350, 1650 - 900 * esc - 30], 18, fill=(20, 20, 25))
    d.text((220, 1650 - 900 * esc - 65), "2 SEMANAS", font=fuente(34), fill="white", anchor="mm")
    if t < T["encoge4"]:
        texto(img, "«Yo también estoy fuerte»", Y + 10, tam=58)
    else:
        texto(img, "«¿Por qué yo no soy así?»", Y + 10, tam=58, color=P.ROJO)
    return flash(img, i)


def escena5(i):  # consejo: tu yo del mes pasado → «¡Soy un CRACK!»… ¡PUM! «sin hacer PIERNA»
    t = i / FPS
    img = FONDO.copy()
    d = ImageDraw.Draw(img)
    # espejo
    d.rounded_rectangle([70, 760, 470, 1620], 30, fill=(170, 210, 230), outline=(120, 80, 40), width=18)
    pegar(img, PEQUE, 270, 1560, 0.55)
    d.text((270, 820), "HACE 1 MES", font=fuente(40), fill=(20, 20, 25), anchor="mm")
    cartel(d, 540, Y - 140, "Compárate con TU yo", VERDE)
    cartel(d, 540, Y - 25, "del mes pasado", VERDE)
    if t < T["pum5"]:
        pegar(img, FLEX if t > T["crack5"] else ORGULLO, 730, BASE - 10 * abs(math.sin(t * 6)), 0.75)
        d.text((730, 860), "+5 kg en press", font=fuente(44), fill=P.AMARILLO, anchor="mm", stroke_width=5,
               stroke_fill=(0, 0, 0))
        if t > T["crack5"]:
            texto(img, "«¡Soy un CRACK!»", Y + 120, tam=70)
    else:
        pegar(img, MIEDO, 730, BASE, 0.75)
        # círculo rojo en las piernas
        d.ellipse([610, 1420, 850, 1690], outline=P.ROJO, width=12)
        if t - T["pum5"] < 0.6:
            texto(img, "¡PUM!", 1000, tam=120, color=P.ROJO)
        cartel(d, 540, Y + 110, "…pero sigues sin", P.ROJO)
        cartel(d, 540, Y + 225, "hacer PIERNA", P.ROJO)
    return flash(img, i)


def escena6(i):  # pregunta + bucle: otra vez en la cama con el móvil
    t = i / FPS
    img = NOCHE.copy()
    d = ImageDraw.Draw(img)
    cama(img, d, t, "«Este vídeo y a dormir…»", yf=Y + 120)
    if t > T["preg6"]:
        cartel(d, 540, Y - 140, "¿Cuál cometes tú?", AZUL)
        cartel(d, 540, Y - 25, "¿1, 2 o 3?", MORADO)
    return flash(img, i)


ESCENAS = [(escena1, 4.0), (escena2, 5.4), (escena3, 5.6), (escena4, 4.2), (escena5, 4.8), (escena6, 4.2)]


def audio(total, ruta):
    """Ritmo propio + «pum» en los golpes + «ding» en la pregunta. Todo generado con ffmpeg."""
    ritmo(total, "tmp_ritmo.wav")
    ding = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    pum = "0.9*sin(2*PI*(55+120*exp(-t*25))*t)*exp(-t*9)"
    ini = [sum(dur for _, dur in ESCENAS[:k]) for k in range(len(ESCENAS))]
    golpes = [ini[0] + T["todos1"], ini[1] + T["dia2"], ini[2] + T["pollo3"], ini[3] + T["encoge4"],
              ini[4] + T["pum5"]]
    md = int((ini[5] + T["preg6"]) * 1000)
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
        tiempos = {1: [0, 3.0], 2: [1.0, 3.0, 4.5], 3: [0.5, 1.8, 3.5, 5.0], 4: [0.5, 3.5], 5: [1.5, 3.5],
                   6: [1.0]}
        for n, (fn, _) in enumerate(ESCENAS, 1):
            for ts in tiempos[n]:
                fn(int(ts * FPS)).convert("RGB").save(f"prueba/{n}_{ts}.png")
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
    print("hecho:", SALIDA, round(total, 1), "s")
