# Vídeo 2026-11-28: "Mito: ¿el músculo se convierte en grasa?" (CON voz, sábado)
# Formato: mito del gym explicado con humor (línea del calendario: enseñar haciendo reír).
# Dato correcto: músculo y grasa son tejidos distintos; uno no se transforma en el otro.
# Fuentes: vitonica.com y maldita.es (Maldita Ciencia).
# Crea una imagen por escena en assets/2026-11-28/ (para vidiq_compose)
#   python3 video_2026-11-28.py
import math, os
from PIL import ImageDraw
import personaje as P
from video_ejemplo import FONDO, texto, pegar, gota, fuente, W, H

CARPETA = "assets/2026-11-28"
os.makedirs(CARPETA, exist_ok=True)
Y = 330  # títulos más abajo para que no se corten en el perfil
VERDE = (90, 200, 110)


def sofa(d):
    d.rounded_rectangle([90, 1250, 990, 1470], 40, fill=(120, 70, 160), outline=(0, 0, 0), width=8)
    d.rounded_rectangle([90, 1000, 990, 1290], 50, fill=(140, 85, 185), outline=(0, 0, 0), width=8)
    for x in (60, 950):
        d.rounded_rectangle([x, 1150, x + 70, 1470], 30, fill=(120, 70, 160), outline=(0, 0, 0), width=8)


def bolsa_patatas(d, x, y):
    d.polygon([(x - 70, y - 100), (x + 70, y - 100), (x + 85, y + 100), (x - 85, y + 100)],
              fill=P.AMARILLO, outline=(0, 0, 0), width=6)
    d.text((x, y), "PATATAS", font=fuente(30), fill=P.ROJO, anchor="mm")


def calendario(d, x0, y0, linea1, linea2):
    d.rectangle([x0, y0, x0 + 360, y0 + 300], fill="white", outline=(0, 0, 0), width=8)
    d.rectangle([x0, y0, x0 + 360, y0 + 80], fill=P.ROJO, outline=(0, 0, 0), width=8)
    d.text((x0 + 180, y0 + 40), linea1, font=fuente(46), fill="white", anchor="mm")
    d.text((x0 + 180, y0 + 190), linea2, font=fuente(56), fill=(0, 0, 0), anchor="mm")


def sello(img, txt, cx, cy, color=P.ROJO):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx - 260, cy - 95, cx + 260, cy + 95], 30, outline=color, width=18)
    d.text((cx, cy), txt, font=fuente(130), fill=color, anchor="mm")


# 1. Gancho: Pechuga deja el gym una semana (sofá)
img = FONDO.copy()
d = ImageDraw.Draw(img)
sofa(d)
calendario(d, 620, 600, "SIN GYM", "7 días")
pegar(img, P.dibujar(cara="normal"), 400, 1500, 0.95)
bolsa_patatas(d, 760, 1230)
texto(img, "Pechuga deja el gym 1 semana…", Y, tam=84)
img.save(f"{CARPETA}/1.png")

# 2. Pánico: ¿se le convierte la pechuga en grasa?
img = FONDO.copy()
d = ImageDraw.Draw(img)
pegar(img, P.dibujar(cara="miedo"), W / 2, 1700, 1.25)
for x, y in ((180, 900), (900, 860), (230, 1180)):
    gota(d, x, y)
d.text((900, 1150), "?", font=fuente(200), fill=P.AMARILLO, anchor="mm",
       stroke_width=10, stroke_fill=(0, 0, 0))
texto(img, "«¿Mi pechuga se va a convertir en grasa?»", Y, tam=80)
img.save(f"{CARPETA}/2.png")

# 3. MITO: músculo y grasa son tejidos distintos
img = FONDO.copy()
d = ImageDraw.Draw(img)
# músculo (rojo con fibras) y grasa (amarilla con bolitas)
d.ellipse([110, 900, 450, 1180], fill=(200, 60, 60), outline=(0, 0, 0), width=8)
for k in range(5):
    d.line([150, 950 + k * 45, 410, 960 + k * 45], fill=(150, 30, 30), width=8)
d.ellipse([630, 900, 970, 1180], fill=(255, 220, 120), outline=(0, 0, 0), width=8)
for x, y in ((700, 980), (800, 960), (890, 1010), (730, 1090), (850, 1100)):
    d.ellipse([x - 35, y - 35, x + 35, y + 35], fill=(255, 240, 180), outline=(0, 0, 0), width=4)
d.text((280, 1240), "MÚSCULO", font=fuente(56), fill="white", anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((800, 1240), "GRASA", font=fuente(56), fill="white", anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
# flecha tachada entre los dos
d.line([470, 1040, 600, 1040], fill="white", width=16)
d.polygon([(600, 1010), (640, 1040), (600, 1070)], fill="white")
d.line([500, 970, 590, 1110], fill=P.ROJO, width=18)
d.line([590, 970, 500, 1110], fill=P.ROJO, width=18)
sello(img, "MITO", W / 2, 700)
texto(img, "Son tejidos distintos. Uno no se convierte en el otro", 1340, tam=60, color=P.AMARILLO)
texto(img, "¿El músculo se vuelve grasa?", Y, tam=80)
img.save(f"{CARPETA}/3.png")

# 4. Lo que sí pasa: menos entreno = algo menos de músculo; comer de más = más grasa
img = FONDO.copy()
d = ImageDraw.Draw(img)
pegar(img, P.dibujar(pecho=0.85, cara="miedo"), 330, 1600, 0.85)
bolsa_patatas(d, 800, 1250)
d.text((330, 870), "− músculo", font=fuente(64), fill=(140, 200, 255), anchor="mm",
       stroke_width=7, stroke_fill=(0, 0, 0))
d.text((800, 1060), "+ grasa", font=fuente(64), fill=P.AMARILLO, anchor="mm",
       stroke_width=7, stroke_fill=(0, 0, 0))
texto(img, "Lo que sí pasa:", Y, tam=84, color=P.AMARILLO)
texto(img, "Si dejas de entrenar mucho tiempo, pierdes músculo. Si comes de más, ganas grasa", 450, tam=62)
img.save(f"{CARPETA}/4.png")

# 5. Tranquilidad + pregunta final
img = FONDO.copy()
d = ImageDraw.Draw(img)
for k in range(10):
    a = k * math.pi / 5
    d.regular_polygon((W / 2 + 460 * math.cos(a), 1180 + 400 * math.sin(a), 24), 4,
                      rotation=45, fill=P.AMARILLO)
pegar(img, P.dibujar(pecho=1.3, cara="orgulloso", brazos="arriba"), W / 2, 1640, 1.0)
texto(img, "¿Tú también te lo creías?", Y, tam=84, color=P.AMARILLO)
texto(img, "1 semana de descanso no te quita los músculos", 560, tam=62)
img.save(f"{CARPETA}/5.png")
print("hecho")
