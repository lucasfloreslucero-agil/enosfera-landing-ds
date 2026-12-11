"""Arma index.html a partir de fuente/index.src.html.

- {{ICON:nombre}} o {{ICON:nombre:s}} se reemplaza por el SVG de Lucide (lucide-static), en línea.
- {{LOGO}} y {{LOGO_CLARO}} se reemplazan por el logo de Enosfera.
- Copia las fotos de la landing actual a img/, achicadas para web.

Uso: python3 fuente/build.py [carpeta de íconos de lucide-static] [carpeta de fotos]
"""
import os
import re
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
ICONOS = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
    '~/Documents/Claude/enosfera-app/node_modules/lucide-static/icons')
FOTOS = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser(
    '~/Documents/Claude/enosfera-perfiles/assets/img')

# foto: lado mayor máximo en px
IMAGENES = {
    'hero-racimo.jpg': 1280,
    'cata-mesa.jpg': 960,
    'copas-barricas.jpg': 960,
    'cosecha-cajon.jpg': 960,
    'vid-invierno.jpg': 960,
    'portada-vina.jpg': 1080,
    'personas/lucia.jpg': 240,
    'personas/tomas.jpg': 240,
        'personas/pedemonte-vina.jpg': 240,
}

PROVINCIAS = ['Buenos Aires', 'Ciudad de Buenos Aires', 'Catamarca', 'Chaco', 'Chubut', 'Córdoba', 'Corrientes',
              'Entre Ríos', 'Formosa', 'Jujuy', 'La Pampa', 'La Rioja', 'Mendoza', 'Misiones', 'Neuquén', 'Río Negro',
              'Salta', 'San Juan', 'San Luis', 'Santa Cruz', 'Santa Fe', 'Santiago del Estero',
              'Tierra del Fuego', 'Tucumán', 'Fuera de Argentina']

# Las 13 preguntas de la landing publicada, sin cambios de texto.
FAQ = [
    ('¿Cuánto cuesta, de punta a punta?', 'Postularte, crear tu espacio y participar de la comunidad no tiene costo. Cuando vendés, quien compra paga un cargo por servicio del 10 %, que ya está incluido en el precio final que ve. De tu lado, solo se descuenta la comisión de Mercado Pago.'),
    ('¿Tengo que dejar mis redes?', 'No. Enosfera complementa lo que ya hacés en redes: seguís publicando donde quieras y sumás tu espacio en Enosfera para organizar tus propuestas y cobrar.'),
    ('¿Cuánto tiempo me lleva empezar?', 'Postularte lleva unos minutos. Si avanzamos, coordinamos una charla y te acompañamos a armar tu espacio y tu primera propuesta.'),
    ('¿Mi comunidad sigue siendo mía?', 'Sí. Tu espacio lleva tu nombre, los contenidos que publicás son tuyos y tu comunidad puede seguirte también en tus otros canales.'),
    ('¿Qué necesito para empezar a cobrar?', 'CUIT y una cuenta de Mercado Pago. Te los pedimos recién cuando publicás tu primera propuesta paga. Para lanzar una preventa de vino, además, la inscripción en el INV, la licencia provincial para comercializar bebidas alcohólicas y la habilitación municipal.'),
    ('¿Cómo se acreditan los pagos?', 'En tu cuenta de Mercado Pago, según el plazo de acreditación configurado en esa cuenta.'),
    ('¿Qué pasa si cancelo una experiencia?', 'Se devuelve el importe total a las personas que compraron, incluido el cargo por servicio.'),
    ('¿Quién puede lanzar una preventa?', 'Quienes hacen el vino, como bodegas, productores, fincas y comercios, con productos propios. Cada preventa tiene un objetivo y dura hasta 30 días.'),
    ('¿Qué pasa si una preventa no alcanza su objetivo?', 'Se devuelve el 100 % a cada persona que compró, incluido el cargo por servicio. Cada preventa informa su objetivo, su plazo y sus condiciones antes de comprar.'),
    ('¿Qué recibo cuando compro en preventa?', 'Un comprobante digital único que respalda tu compra y sirve para retirar el producto cuando esté disponible. Mientras tanto, quien la lanzó puede contarte cómo avanzan la cosecha, la elaboración y el embotellado.'),
    ('¿Puedo regalar o transferir una experiencia?', 'Sí. Las experiencias, las publicaciones exclusivas y los comprobantes de preventa se pueden regalar o transferir a otra persona dentro de Enosfera, sin costo y hasta 3 veces por comprobante. Quien recibe tiene que aceptarlo y, una vez aceptado, no se puede revertir. No se permite la reventa.'),
    ('¿Cómo funcionan las valoraciones?', 'Quienes participan de una propuesta pueden valorarla después de vivirla. Las valoraciones se muestran en tu espacio y construyen tu reputación.'),
    ('¿Puedo ver cómo le va a mi espacio?', 'Sí. Desde tu panel ves tus seguidores, las lecturas de tus publicaciones, las inscripciones y tus ventas.'),
]
MAS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path class="v" d="M12 5v14"/></svg>'


def icono(m):
    nombre, chico = m.group(1), m.group(2)
    svg = open(os.path.join(ICONOS, nombre + '.svg'), encoding='utf8').read()
    interior = re.search(r'>\s*(<(?:path|circle|rect|line|polyline|polygon|ellipse).*)</svg>', svg, re.S).group(1)
    interior = re.sub(r'\s+', ' ', interior).strip()
    return '<svg class="i%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (' s' if chico else '', interior)


def logo(liquido, aro):
    return ('<svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true">'
            '<path d="M6.08 30 55.06 44A26 26 0 0 1 6.08 30Z" fill="%s"/>'
            '<circle cx="32" cy="32" r="26" fill="none" stroke="%s" stroke-width="6"/></svg>' % (liquido, aro))


def main():
    src = open(os.path.join(BASE, 'index.src.html'), encoding='utf8').read()
    out = src.replace('{{LOGO_CLARO}}', logo('#E9A98F', '#F5F1EA')).replace('{{LOGO}}', logo('#D0633F', '#143568'))
    out = out.replace('{{PROVINCIAS}}', ''.join('<option>%s</option>' % p for p in PROVINCIAS))
    out = out.replace('{{FAQ}}', '\n'.join(
        '      <details name="faq"%s><summary><span>%s</span>%s</summary><p>%s</p></details>' % (' open' if i == 0 else '', q, MAS, r)
        for i, (q, r) in enumerate(FAQ)))
    out = re.sub(r'\{\{ICON:([\w-]+)(?::(s))?\}\}', icono, out)
    assert '{{' not in out, 'quedaron marcadores sin reemplazar'
    open(os.path.join(RAIZ, 'index.html'), 'w', encoding='utf8').write(out)

    for nombre, ancho in IMAGENES.items():
        destino = os.path.join(RAIZ, 'img', nombre)
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        # -Z lleva el lado mayor a ese tamaño (los valores son los de cada original o menos).
        subprocess.run(['sips', '-Z', str(ancho), '-s', 'format', 'jpeg',
                        '-s', 'formatOptions', '78', os.path.join(FOTOS, nombre), '--out', destino],
                       check=True, capture_output=True)
    print('index.html', len(out) // 1024, 'KB ·', len(IMAGENES), 'fotos')


if __name__ == '__main__':
    main()
