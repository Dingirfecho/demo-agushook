"""Genera videos de prueba (sin marca real) para probar el flujo de punta a punta.
Uso: python3 scripts/videos_prueba.py /tmp/videos"""
import subprocess, sys, pathlib
from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/tmp/videos'); OUT.mkdir(parents=True, exist_ok=True)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def anteojos(d, cx, cy, s, color):
    r = 70 * s
    for dx in (-1, 1):
        d.ellipse([cx + dx * 95 * s - r, cy - r * 0.8, cx + dx * 95 * s + r, cy + r * 0.8], outline=color, width=int(10 * s))
    d.line([cx - 25 * s, cy - 10 * s, cx + 25 * s, cy - 10 * s], fill=color, width=int(8 * s))
    d.line([cx - 165 * s, cy - 20 * s, cx - 230 * s, cy - 50 * s], fill=color, width=int(8 * s))
    d.line([cx + 165 * s, cy - 20 * s, cx + 230 * s, cy - 50 * s], fill=color, width=int(8 * s))

def escena(w, h, fondo, textos, lentes=None, cara=False):
    im = Image.new('RGB', (w, h), fondo); d = ImageDraw.Draw(im)
    if cara:
        d.ellipse([w/2-170, h*0.30-210, w/2+170, h*0.30+210], fill=(232, 190, 160))
    if lentes:
        anteojos(d, w/2, lentes[0] * h, lentes[1], (20, 20, 20))
    for (t, y, tam, col) in textos:
        f = ImageFont.truetype(FONT, tam)
        for i, linea in enumerate(t.split('\n')):
            bw = d.textlength(linea, font=f)
            d.text(((w-bw)/2, y*h + i*tam*1.2), linea, font=f, fill=col, stroke_width=3, stroke_fill=(0, 0, 0))
    return im

def video(nombre, w, h, escenas):
    tmp = OUT / (nombre + '_frames'); tmp.mkdir(exist_ok=True)
    lista = []
    for i, (dur, im) in enumerate(escenas):
        p = tmp / f'{i:02d}.png'; im.save(p); lista.append(f"file '{p}'\nduration {dur}")
    lista.append(f"file '{tmp / f'{len(escenas)-1:02d}.png'}'")
    (tmp / 'lista.txt').write_text('\n'.join(lista))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(tmp / 'lista.txt'),
                    '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                    '-vf', 'fps=24,format=yuv420p', '-c:v', 'libx264', '-c:a', 'aac', str(OUT / f'{nombre}.mp4')], check=True)

W, H = 540, 960
B = (255, 255, 255); AM = (255, 214, 0)
video('01_gancho_oferta_cta', W, H, [
    (2, escena(W, H, (30, 90, 200), [('¿Se te rompen\nlos anteojos?', 0.12, 46, B)], lentes=(0.55, 1.0))),
    (2, escena(W, H, (240, 240, 240), [('VISTA CLARA', 0.06, 40, AM), ('Así te quedan', 0.72, 40, B)], lentes=(0.30, 0.9), cara=True)),
    (2, escena(W, H, (200, 40, 60), [('50% OFF', 0.30, 90, AM), ('+ envío gratis', 0.48, 44, B)], lentes=(0.72, 0.8))),
    (2, escena(W, H, (20, 140, 90), [('"Los uso todos los días"\n★★★★★', 0.35, 34, B)], cara=True, lentes=(0.30, 0.9))),
    (2, escena(W, H, (30, 30, 30), [('Comprá ahora en\nvistaclara.com', 0.40, 44, AM), ('VISTA CLARA', 0.85, 36, B)])),
])
video('02_intro_lenta_sin_cta', W, H, [
    (4, escena(W, H, (0, 0, 0), [('VISTA CLARA', 0.45, 50, B)])),
    (4, escena(W, H, (60, 60, 60), [('Calidad desde 2025', 0.45, 36, B)])),
    (3, escena(W, H, (240, 240, 240), [], lentes=(0.5, 1.0))),
])
video('03_horizontal_recortado', 960, 540, [
    (3, escena(960, 540, (30, 90, 200), [('Nueva colección', 0.15, 48, B)], lentes=(0.6, 0.8))),
    (5, escena(960, 540, (30, 90, 200), [('Comprá en la web', 0.80, 40, AM)], lentes=(0.5, 0.8))),
])
video('04_sin_oferta', W, H, [
    (2, escena(W, H, (120, 30, 160), [('¿Pantallas todo el día?', 0.12, 40, B)], lentes=(0.55, 1.0))),
    (2, escena(W, H, (240, 240, 240), [('Filtro luz azul', 0.75, 42, (40, 40, 40))], cara=True, lentes=(0.30, 0.9))),
    (2, escena(W, H, (30, 30, 30), [('Buscalos en\nMercadoLibre', 0.40, 46, AM), ('VISTA CLARA', 0.85, 36, B)])),
])
print('\n'.join(str(p) for p in sorted(OUT.glob('*.mp4'))))
