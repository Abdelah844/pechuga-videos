# Pechuga — vídeos de gimnasio

Código para crear los vídeos animados de **Pechuga**, el pollo que nunca entrena pierna.

## Archivos

- `personaje.py` — dibuja a Pechuga. La función `dibujar()` devuelve una imagen del personaje:
  - `pecho`: tamaño del pecho (1.0 normal, 1.5 enorme).
  - `cara`: `"normal"`, `"miedo"` u `"orgulloso"`.
  - `brazos`: `"abajo"` o `"arriba"` (sacando bíceps).
- `video_ejemplo.py` — primer vídeo («Día de pierna»). Sirve de plantilla: cada escena es una función que dibuja un fotograma.
- `perfil_pechuga.png` — foto de perfil de la cuenta.

## Cómo crear un vídeo

```bash
python3 video_ejemplo.py prueba   # guarda una imagen de cada escena para revisarlas
python3 video_ejemplo.py          # crea e0.mp4, e1.mp4... (una por escena)
```

Después se unen las escenas con ffmpeg:

```bash
printf "file e0.mp4\nfile e1.mp4\nfile e2.mp4\nfile e3.mp4\n" > lista.txt
ffmpeg -f concat -safe 0 -i lista.txt -c copy video_final.mp4
```

## Formato

- Vertical 1080x1920, 30 fps.
- Textos grandes arriba, lejos de la parte de abajo y de la derecha (ahí TikTok pone sus botones).

## Portada de los vídeos (2 dic 2026)
TikTok usa el primer fotograma como portada. El primer fotograma NUNCA puede llevar destello blanco ni estar vacío: tiene que verse Pechuga y el título. Usar `flash()` de `video_2026-11-29.py` (ya no blanquea el fotograma 0).

## Reglas para que el vídeo NO aburra (5 dic 2026)
Objetivo: que la gente quiera ver **cómo acaba**. Cada vídeo nuevo tiene que cumplir estas 7 reglas.

1. **Una pregunta grande al principio, respondida al FINAL.** El gancho abre una duda: «¿Lo conseguirá?», «¿Cuánto levanta?», «Adivina qué hace Pechuga». La respuesta solo sale en los últimos 2-3 s. Nunca antes.
2. **Nada de spoilers.** Ni el título, ni la portada, ni el texto de arriba dicen cómo acaba. Mal: «Pechuga suspende todo menos press banca». Bien: «Las notas de Pechuga… mira la última».
3. **Lo mejor, al final.** Si hay una lista (notas, errores, tipos de gente), lo más gracioso va el último. Poner un contador visible («1/3», «2/3», «3/3») para que la gente espere al último.
4. **Mini-sorpresa cada 3-4 s.** Algo cambia: un fallo, un sonido, una cara nueva de Pechuga, un cartel o un giro («Pero entonces…»). Ninguna escena con lo mismo más de 4 s.
5. **Que el espectador apueste.** Mostrar 2 opciones o una predicción («¿Sube o no sube?») ANTES de la respuesta. Así se queda para ver si acertó.
6. **Terminar justo en el remate.** Después del remate, nada largo. La pregunta para comentar va ENCIMA de la última escena (no una escena aparte de 3 s).
7. **Final en bucle.** Que el último fotograma enlace con el primero (por ejemplo, Pechuga vuelve a entrar al gym). Así el vídeo se repite y parece que empieza otra vez.

Formatos que ayudan a la curiosidad (alternarlos para no repetir):
- **«¿Lo conseguirá?»**: Pechuga intenta algo (dominada, sentadilla, abrir un bote). Barra de intento o 3 intentos; el resultado al final.
- **«Adivina»**: «¿Cuánto crees que levanta Pechuga?» con 3 opciones; la respuesta absurda al final.
- **Lista con contador**: «3 errores…» o «4 tipos de…», con el mejor el último.
- **Giro final**: parece que pasa una cosa y al final es otra (como «Estudio después de pierna»).
- **Serie «Parte 1 / Parte 2»**: termina con la duda abierta y «Parte 2 mañana».

Antes de renderizar, comprobar: ¿alguien que solo ve el primer segundo sabe ya cómo acaba? Si la respuesta es sí, cambiar el gancho.

## Duración y tono (pedido del dueño, 30 dic 2026)
- Cada vídeo dura **entre 25 y 30 segundos**.
- Lo primero es que **entretenga y sea gracioso**: más gags, caras exageradas, golpes («¡PUM!»), giros absurdos y un buen remate. El consejo va, pero el humor manda.
- 5-6 escenas, con algo nuevo cada 2-3 s (nada de escenas lentas para rellenar).
