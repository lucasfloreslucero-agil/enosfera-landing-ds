"""Arma index.html, anfitriones.html e ingresar.html a partir de los .src.html de esta carpeta.

Uso: python3 fuente/build.py                propuesta: noindex, sin Analytics, el formulario no envía
     python3 fuente/build.py --produccion   para enosfera.com.ar: Analytics, buscadores y envío a la planilla
"""
import hashlib
import os
import re
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
ICONOS = os.path.expanduser('~/Documents/Claude/enosfera-app/node_modules/lucide-static/icons')
PRODUCCION = '--produccion' in sys.argv

# Dirección pública de la app. Vacía, "Ingresar" lleva a ingresar.html (pedir acceso).
# Cuando la app abra, poné acá su dirección y "Ingresar" entra directo en todas las páginas.
APP_URL = ''
# Cargo por servicio, en %. Tiene que coincidir con el parámetro vigente en la app (Configuración, A-06).
CARGO = '10'
ENDPOINT = 'https://script.google.com/macros/s/AKfycbwtGD0_GRoVjnbKD_ILLf5FAh-ZjdaU8gyHfKAn529YcoTfqTgSYgGVVSuLkFe7ZdhtQg/exec'
SITIO = 'https://enosfera.com.ar/'

PROVINCIAS = ['Buenos Aires', 'Ciudad de Buenos Aires', 'Catamarca', 'Chaco', 'Chubut', 'Córdoba', 'Corrientes',
              'Entre Ríos', 'Formosa', 'Jujuy', 'La Pampa', 'La Rioja', 'Mendoza', 'Misiones', 'Neuquén', 'Río Negro',
              'Salta', 'San Juan', 'San Luis', 'Santa Cruz', 'Santa Fe', 'Santiago del Estero',
              'Tierra del Fuego', 'Tucumán', 'Fuera de Argentina']

FAQ_PUBLICO = [
    ('¿Qué es Enosfera?', 'Es una plataforma que te conecta con quienes hacen y comparten el vino. En un mismo lugar los seguís, leés lo que publican, reservás sus catas, visitas y cursos, y comprás sus vinos en preventa.'),
    ('¿Qué es un anfitrión?', 'Es quien hace, enseña, recomienda o cuenta el vino y lo comparte en Enosfera: una bodega, una vinoteca, una sommelier, un docente o alguien que crea contenido. Cada anfitrión tiene su espacio, y seguirlo es gratis.'),
    ('¿Cuánto cuesta?', 'Sumarte, seguir a quienes te interesan y leer sus publicaciones abiertas no tiene costo. Cuando reservás o comprás algo, el precio final que ves ya incluye el ' + CARGO + ' % de servicio de Enosfera.'),
    ('¿Cuándo puedo entrar?', 'Estamos abriendo de a poco. Dejanos tu email y te escribimos cuando puedas entrar.'),
    ('¿Tengo que saber de vino?', 'No. Hay propuestas para quien recién empieza y para quien ya tiene camino recorrido.'),
    ('¿Cómo funciona una preventa?', 'Es una forma de apoyar a quien hace el vino: lo comprás antes de que esté listo y accedés a un precio diferencial, más bajo que el del día en que sale a la venta. Si la preventa llega a su cantidad mínima, se confirma y retirás tu compra con tu comprobante digital. Si no llega, se devuelve el 100 %. Es una compra anticipada, no una inversión.'),
    ('¿Qué pasa si se cancela una experiencia?', 'Se devuelve el importe total a quienes compraron, incluido el cargo por servicio.'),
    ('¿Cómo regalo un lugar?', 'Reservás dos lugares o más y le pasás uno a quien quieras, sin costo extra. La otra persona lo acepta y recibe su propio comprobante. Cada comprobante se puede regalar hasta 3 veces y, una vez aceptado, no se puede revertir. No se permite la reventa.'),
]
FAQ_CREADORES = [
    ('¿Cuánto cuesta, de punta a punta?', 'Postularte y abrir tu espacio no tiene costo. Cuando vendés, quien compra paga un cargo por servicio del ' + CARGO + ' %, que ya está incluido en el precio final que ve. De tu lado, solo se descuenta la comisión de Mercado Pago.'),
    ('¿Qué hace un anfitrión en Enosfera?', 'Abre su espacio, publica lo que sabe y ofrece catas, visitas, cursos o encuentros. Si hace vino, también puede lanzar preventas. Su comunidad lo sigue gratis.'),
    ('¿Cuándo tengo la plata?', 'Se acredita en tu cuenta de Mercado Pago, según el plazo de acreditación configurado en esa cuenta.'),
    ('¿Tengo que dejar mis redes?', 'No. Seguís publicando donde quieras y sumás tu espacio en Enosfera para organizar tus propuestas y cobrar.'),
    ('¿Mi comunidad sigue siendo mía?', 'Sí. Tu espacio lleva tu nombre, los contenidos que publicás son tuyos y tu comunidad puede seguirte también en tus otros canales.'),
    ('¿Tengo que ser profesional del vino?', 'No hace falta un título. Si tenés una vinoteca, un proyecto o una comunidad y algo para compartir sobre vino, podés postularte. Leemos cada postulación.'),
    ('¿Quién puede lanzar una preventa?', 'Quienes hacen el vino, como bodegas, productores y fincas, con productos propios. Cada preventa tiene un objetivo, un precio más bajo que el de lanzamiento y dura hasta 30 días.'),
    ('¿Qué pasa si cancelo una experiencia?', 'Se devuelve el importe total a las personas que compraron, incluido el cargo por servicio.'),
    ('¿Qué pasa cuando alguien regala un lugar?', 'La otra persona lo acepta y recibe su propio comprobante. En tu lista de participantes aparece quien va a ir, y vos cobrás lo mismo.'),
    ('¿Cómo funcionan las valoraciones?', 'Quienes participan de una propuesta pueden valorarla después de vivirla. Las valoraciones se muestran en tu espacio y construyen tu reputación.'),
]
MAS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path class="v" d="M12 5v14"/></svg>'

INGRESAR = APP_URL.rstrip('/') + '/ingresar' if APP_URL else 'ingresar.html'
PAGINAS = {
    'index': dict(
        titulo='Enosfera · La plataforma que te conecta con quienes hacen el vino',
        desc='Enosfera te conecta con quienes hacen y comparten el vino. Seguí a bodegas, vinotecas y sommeliers, aprendé en sus catas y cursos y apoyá sus proyectos en preventa.',
        faq=FAQ_PUBLICO, url='', cta=('#sumate', 'Sumate gratis'),
        menu=[('#anfitriones', 'Seguir'), ('#aprender', 'Aprender'), ('#preventas', 'Apoyar'), ('#preguntas', 'Preguntas'),
              ('anfitriones.html', 'Ser anfitrión')]),
    'anfitriones': dict(
        titulo='Enosfera para anfitriones · Conectá con quienes disfrutan el vino',
        desc='Tu espacio para que tu comunidad te siga, aprenda con vos y apoye tus proyectos. Para bodegas, vinotecas, sommeliers y creadores de contenido.',
        faq=FAQ_CREADORES, url='anfitriones.html', cta=('#postular', 'Postulate'),
        menu=[('#que-ofrecer', 'Qué podés ofrecer'), ('#negocio', 'Cuánto recibís'), ('#preventas', 'Preventas'),
              ('#preguntas', 'Preguntas'), ('index.html', 'Quiero disfrutar el vino')]),
    'ingresar': dict(
        titulo='Ingresar · Enosfera', desc='Pedí tu acceso a Enosfera.', faq=[], url='ingresar.html',
        cta=('index.html', 'Ver el inicio'),
        menu=[('index.html', 'Inicio'), ('anfitriones.html', 'Para anfitriones')]),
}


def pesos(n):
    return '$ ' + format(round(n), ',').replace(',', '.')


def leer(nombre):
    return open(os.path.join(BASE, nombre), encoding='utf8').read()


def icono(m):
    svg = open(os.path.join(ICONOS, m.group(1) + '.svg'), encoding='utf8').read()
    interior = re.search(r'>\s*(<(?:path|circle|rect|line|polyline|polygon|ellipse).*)</svg>', svg, re.S).group(1)
    return '<svg class="i%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (
        ' s' if m.group(2) else '', re.sub(r'\s+', ' ', interior).strip())


def logo(liquido, aro):
    return ('<svg width="30" height="30" viewBox="0 0 64 64" aria-hidden="true">'
            '<path d="M6.08 30 55.06 44A26 26 0 0 1 6.08 30Z" fill="%s"/>'
            '<circle cx="32" cy="32" r="26" fill="none" stroke="%s" stroke-width="6"/></svg>' % (liquido, aro))


def cabeza(nombre, p):
    c = ['<!doctype html>', '<html lang="es-AR">', '<head>', '<meta charset="utf-8">']
    if nombre == 'index':
        # Los links cortos ya difundidos (?perfil=productor, etc.) van a la página de anfitriones, con sus UTM.
        # También los que apuntaban al formulario de la portada anterior (#postular).
        c.append("<script>if(location.hash==='#postular'||/^(productor|vinoteca|sommelier|creador)$/.test(new URLSearchParams(location.search).get('perfil')))"
                 "location.replace('anfitriones.html'+location.search+location.hash)</script>")
    if PRODUCCION:
        c += ['<!-- Etiqueta de Google (Analytics), cuenta hola.enosfera@gmail.com -->',
              '<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-N69BQD7W"></script>',
              "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date())</script>",
              '<meta name="google-site-verification" content="CO-fa1ZVTdmmjSr4l2GSYoxXxIWDHpA6FwCOYuh6oeE">']
    if not PRODUCCION or nombre == 'ingresar':
        c.append('<meta name="robots" content="noindex, nofollow">')
    c += ['<meta name="viewport" content="width=device-width, initial-scale=1">',
          '<title>%s</title>' % p['titulo'],
          '<meta name="description" content="%s">' % p['desc'],
          '<meta name="theme-color" content="%s">' % ('#0B1E3B' if nombre == 'anfitriones' else '#F5F1EA')]
    if PRODUCCION:
        c += ['<link rel="canonical" href="%s%s">' % (SITIO, p['url']),
              '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Enosfera">',
              '<meta property="og:locale" content="es_AR">',
              '<meta property="og:url" content="%s%s">' % (SITIO, p['url']),
              '<meta property="og:title" content="%s">' % p['titulo'],
              '<meta property="og:description" content="%s">' % p['desc'],
              # Se generan con fuente/compartir/generar.py y viven en assets/img del sitio publicado.
              '<meta property="og:image" content="%sassets/img/compartir-%s.jpg">' % (SITIO, 'anfitriones' if nombre == 'anfitriones' else 'inicio'),
              '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
              '<meta property="og:image:alt" content="%s">' % p['titulo'],
              '<meta name="twitter:card" content="summary_large_image">',
              '<link rel="apple-touch-icon" href="assets/img/icono-180.png">']
    c += ['''<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cpath d='M6.08 30 55.06 44A26 26 0 0 1 6.08 30Z' fill='%23D0633F'/%3E%3Ccircle cx='32' cy='32' r='26' fill='none' stroke='%23143568' stroke-width='6'/%3E%3C/svg%3E">''',
          '<link rel="preconnect" href="https://fonts.googleapis.com">',
          '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
          '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600&family=Petrona:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap">',
          '<link rel="stylesheet" href="estilos.css">',
          "<script>if('IntersectionObserver' in window)document.documentElement.classList.add('js-anim');"
          "window.ENOSFERA={propuesta:%s,endpoint:'%s'}</script>" % ('false' if PRODUCCION else 'true', ENDPOINT if PRODUCCION else ''),
          '</head>', '<body class="es-anf">' if nombre == 'anfitriones' else '<body>']
    if not PRODUCCION:
        c.append('<div class="vista">Propuesta en revisión. El formulario se puede probar, pero no envía datos.</div>')
    inicio = '#inicio' if nombre == 'index' else 'index.html'
    c.append('''<header class="nav" id="nav">
  <div class="nav__in">
    <a class="logo" href="%s" aria-label="Enosfera%s, ir al inicio">%s<span>enosfera%s</span></a>
    <nav class="nav__links" id="nav-links" aria-label="Secciones">%s<a class="solo-menu" href="%s">Ingresar</a></nav>
    <a class="nav__ing" href="%s">Ingresar</a>
    <a class="btn btn--p btn--sm" href="%s">%s</a>
    <button class="nav__menu" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Abrir menú"><span class="i-m">{{ICON:menu}}</span><span class="i-x">{{ICON:x}}</span></button>
  </div>
</header>
''' % (inicio, *((' para anfitriones', '{{LOGO_CLARO}}', '<small>anfitriones</small>') if nombre == 'anfitriones' else ('', '{{LOGO}}', '')), ''.join('<a href="%s">%s</a>' % x for x in p['menu']), INGRESAR, INGRESAR, *p['cta']))
    return '\n'.join(c)


PIE = '''
<footer class="foot">
  <div class="wrap">
    <div class="foot__top">
      <div><a class="logo" href="index.html" aria-label="Enosfera, ir al inicio">{{LOGO_CLARO}}<span>enosfera</span></a><p>El mundo del vino en tus manos.</p></div>
      <nav aria-label="Pie de página"><a href="anfitriones.html">Para anfitriones</a><a href="{{LEGALES}}terminos.html">Términos y condiciones</a><a href="{{LEGALES}}privacidad.html">Política de privacidad</a><a href="mailto:hola@enosfera.com.ar">hola@enosfera.com.ar</a></nav>
    </div>
    <div class="foot__b"><span>Beber con moderación. Prohibida su venta a menores de 18 años.</span><span>© 2026 Enosfera</span></div>
  </div>
</footer>
<script src="comun.js"></script>
</body>
</html>
'''


def main():
    for nombre, p in PAGINAS.items():
        out = cabeza(nombre, p) + leer(nombre + '.src.html') + PIE
        cambios = [('{{FORM_MIEMBRO}}', leer('form-miembro.html').rstrip()), ('{{TRAMPA_Y_ACEPTA}}', leer('trampa.html').strip()),
                   ('{{LEGALES}}', '' if PRODUCCION else SITIO), ('{{CARGO}}', CARGO), ('{{EJ_CARGO}}', pesos(50000 * float(CARGO) / 100)),
                   ('{{EJ_FINAL}}', pesos(50000 * (1 + float(CARGO) / 100))),
                   ('{{PROVINCIAS}}', ''.join('<option>%s</option>' % x for x in PROVINCIAS)),
                   ('{{FAQ}}', '\n'.join('      <details name="faq"%s><summary><span>%s</span>%s</summary><p>%s</p></details>'
                                         % (' open' if i == 0 else '', q, MAS, r) for i, (q, r) in enumerate(p['faq']))),
                   ('{{LOGO_CLARO}}', logo('#E9A98F', '#F5F1EA')), ('{{LOGO}}', logo('#D0633F', '#143568'))]
        for a, b in cambios:
            out = out.replace(a, b)
        out = re.sub(r'\{\{ICON:([\w-]+)(?::(s))?\}\}', icono, out)
        # La versión en la dirección evita que quien ya visitó la página vea estilos o código viejos.
        for f in ('estilos.css', 'comun.js'):
            out = out.replace('"%s"' % f, '"%s?v=%s"' % (f, hashlib.md5(leer(f).encode()).hexdigest()[:8]))
        for f in ('video/enosfera.mp4', 'img/video-portada.jpg'):  # quien ya entró también ve el video nuevo
            with open(os.path.join(RAIZ, f), 'rb') as h:
                out = out.replace('"%s"' % f, '"%s?v=%s"' % (f, hashlib.md5(h.read()).hexdigest()[:8]))
        if nombre == 'ingresar':  # el formulario es lo primero que se ve: sin animación de entrada
            out = out.replace('class="form reveal"', 'class="form"')
        assert '{{' not in out, 'quedaron marcadores sin reemplazar en ' + nombre
        open(os.path.join(RAIZ, nombre + '.html'), 'w', encoding='utf8').write(out)
        print(nombre + '.html', len(out) // 1024, 'KB')
    # La página se llamó creadores.html: quien tenga ese link llega igual.
    open(os.path.join(RAIZ, 'creadores.html'), 'w', encoding='utf8').write(
        '<!doctype html><html lang="es-AR"><meta charset="utf-8"><meta name="robots" content="noindex"><title>Enosfera para anfitriones</title>'
        "<script>location.replace('anfitriones.html'+location.search+location.hash)</script>"
        '<meta http-equiv="refresh" content="0;url=anfitriones.html"><a href="anfitriones.html">Enosfera para anfitriones</a></html>')
    for f in ('estilos.css', 'comun.js'):
        open(os.path.join(RAIZ, f), 'w', encoding='utf8').write(leer(f))
    print('modo', 'producción' if PRODUCCION else 'propuesta')


if __name__ == '__main__':
    main()
