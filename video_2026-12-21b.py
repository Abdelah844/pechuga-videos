# Vídeo 2026-12-21 CON voz: "Pechuga en la cena de Navidad". Misma animación que video_2026-12-21.py,
# con la voz de ElevenLabs «Antonio» (hecha GRATIS por el dueño) acelerada a 1,25x.
#   python3 video_2026-12-21b.py prueba  -> imágenes en prueba/
#   python3 video_2026-12-21b.py         -> crea videos/2026-12-21b.mp4 (voz + ritmo bajito + «ding»)
import os, subprocess, sys
from importlib import import_module
from video_ejemplo import W, H, FPS

v = import_module("video_2026-12-21")
ritmo = v.ritmo

SALIDA = "videos/2026-12-21b.mp4"
AUDIO = "audio/2026-12-21.mp3"
VEL = 1.25
# Cortes en las pausas de la voz entre frases (segundos ya a 1,25x). La voz acaba en unos 25,7 s.
CORTES = [0, 6.64, 10.0, 13.08, 18.88, 26.2]
v.GIRO4 = 21.0 / VEL - CORTES[3]   # «Pechuga, el turrón es sobre todo azúcar» (21,08 s en la voz original)
v.BUCLE5 = 24.3 - CORTES[4]          # llega otro plato durante «¿Quién más? Comenta yo»
FUNCIONES = [v.escena1, v.escena2, v.escena3, v.escena4, v.escena5]
ESCENAS = [(f, CORTES[k + 1] - CORTES[k]) for k, f in enumerate(FUNCIONES)]
DING = CORTES[3] + v.GIRO4


def audio(total, ruta):
    ritmo(total, "tmp_ritmo.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", AUDIO, "-af", f"atempo={VEL},volume=1.6,apad",
                    "-t", str(total), "tmp_voz.wav"], check=True)
    expr = "0.6*sin(2*PI*1320*t)*exp(-5*t)+0.4*sin(2*PI*1980*t)*exp(-7*t)"
    ms = int(DING * 1000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "tmp_ritmo.wav", "-i", "tmp_voz.wav",
                    "-f", "lavfi", "-t", "0.8", "-i", f"aevalsrc={expr}:s=44100",
                    "-filter_complex", f"[0:a]volume=0.18[r];[2:a]adelay={ms}|{ms},volume=0.4,apad[b];"
                    "[1:a][r][b]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-ac", "2", ruta], check=True)
    os.remove("tmp_ritmo.wav")
    os.remove("tmp_voz.wav")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prueba":
        os.makedirs("prueba", exist_ok=True)
        for n, (fn, dur) in enumerate(ESCENAS):
            fn(int(dur * FPS * 0.9)).convert("RGB").save(f"prueba/{n + 1}.png")
        sys.exit()
    total = CORTES[-1]
    audio(total, "tmp_audio.wav")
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
