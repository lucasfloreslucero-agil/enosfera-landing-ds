"""Genera las imágenes que se ven al compartir cada landing (1200 x 630).

Uso: python3 fuente/compartir/generar.py <carpeta de salida>   (necesita Google Chrome y macOS)
"""
import os
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(AQUI, '..', '..', 'img')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
FUENTES = 'https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&family=Petrona:ital,wght@0,500;0,600;1,500&display=swap'

IMAGENES = {
    'compartir-inicio': dict(
        fondo='#F5F1EA', titulo='#1C2738', enfasis='#143568', texto='#3A4A5F', acento='#B94C32', aro='#143568', marca='#143568',
        liquido='#D0633F', etiqueta='', h='La plataforma que te conecta con <em>quienes hacen y comparten el vino.</em>',
        p='Seguí a bodegas, vinotecas y sommeliers, aprendé con ellos y apoyá sus proyectos.',
        url='enosfera.com.ar', foto='hero-racimo.jpg', pos='50% 40%'),
    'compartir-anfitriones': dict(
        fondo='#0B1E3B', titulo='#F5F1EA', enfasis='#E9A98F', texto='#C5CCD8', acento='#E9A98F', aro='#F5F1EA', marca='#F5F1EA',
        liquido='#D0633F', etiqueta='anfitriones', h='Tu espacio para conectar con <em>quienes disfrutan el vino.</em>',
        p='Para bodegas, vinotecas, sommeliers y creadores de contenido.',
        url='enosfera.com.ar', foto='copas-barricas.jpg', pos='50% 50%'),
}

HTML = '''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{fuentes}"><style>
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;background:{fondo};font-family:Archivo,sans-serif;display:flex}}
.t{{width:770px;padding:64px 48px 60px 72px;display:flex;flex-direction:column}}
.m{{display:flex;align-items:center;gap:16px;font:600 38px/1 Petrona,serif;color:{marca}}}
.m small{{font:500 22px/1 Archivo,sans-serif;color:{acento};border-left:2px solid {acento};padding-left:16px}}
h1{{font:500 58px/1.1 Petrona,serif;color:{titulo};margin-top:46px;text-wrap:balance}}h1 em{{color:{enfasis}}}
p{{font-size:27px;line-height:1.4;color:{texto};margin-top:26px;text-wrap:balance}}.u{{margin-top:auto;font-size:25px;font-weight:600;color:{acento}}}
.f{{flex:1;background:url("file://{ruta}") {pos}/cover}}</style>
<div class="t"><div class="m"><svg width="50" height="50" viewBox="0 0 64 64"><path d="M6.08 30 55.06 44A26 26 0 0 1 6.08 30Z" fill="{liquido}"/><circle cx="32" cy="32" r="26" fill="none" stroke="{aro}" stroke-width="6"/></svg>enosfera{sello}</div>
<h1>{h}</h1><p>{p}</p><div class="u">{url}</div></div><div class="f"></div>'''

salida = os.path.abspath(sys.argv[1])
os.makedirs(salida, exist_ok=True)
tmp = tempfile.mkdtemp()
try:
    for nombre, d in IMAGENES.items():
        pagina, png = os.path.join(tmp, nombre + '.html'), os.path.join(tmp, nombre + '.png')
        sello = '<small>%s</small>' % d['etiqueta'] if d['etiqueta'] else ''
        with open(pagina, 'w', encoding='utf8') as f:
            f.write(HTML.format(fuentes=FUENTES, ruta=os.path.abspath(os.path.join(IMG, d['foto'])), sello=sello, **d))
        try:
            subprocess.run([CHROME, '--headless=new', '--user-data-dir=' + os.path.join(tmp, 'perfil'), '--no-first-run', '--hide-scrollbars',
                            '--window-size=1200,630', '--virtual-time-budget=8000', '--screenshot=' + png, 'file://' + pagina],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=40)
        except subprocess.TimeoutExpired:
            pass  # Chrome a veces no cierra solo después de guardar la captura
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '82', png, '--out', os.path.join(salida, nombre + '.jpg')],
                       check=True, stdout=subprocess.DEVNULL)
        print(nombre + '.jpg', os.path.getsize(os.path.join(salida, nombre + '.jpg')) // 1024, 'KB')
finally:
    shutil.rmtree(tmp, ignore_errors=True)
