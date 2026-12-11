---
version: alpha
name: Enosfera
description: Sistema de diseño de Enosfera, la plataforma donde productores, sommeliers y creadores del vino arman su espacio propio. Papel piedra cálido, serif editorial liviana (Petrona) con sans calma (Archivo), tinta como color de marca y arcilla como único acento, reservado para la acción que importa. Pocas cosas por pantalla, líneas finas en lugar de cajas y movimiento casi imperceptible.

colors:
  # Marca
  tinta: "#143568"
  tinta-hover: "#0F2950"
  tinta-noche: "#0B1E3B"
  tinta-suave: "#DEE6F1"
  # Acento único (acción principal)
  arcilla: "#B94C32"
  arcilla-hover: "#933A25"
  arcilla-pressed: "#7A2F1D"
  arcilla-suave: "#F9E6DD"
  arcilla-clara: "#E9A98F"
  on-arcilla: "#FFFFFF"
  # Superficies
  piedra: "#F5F1EA"
  papel: "#FBFAF9"
  piedra-honda: "#ECE6DB"
  hilo: "#E2DBCD"
  borde-campo: "#8F8472"
  # Texto
  pizarra: "#1C2738"
  pizarra-media: "#3A4A5F"
  cuero: "#6F553C"
  on-noche: "#F5F1EA"
  on-noche-media: "#C5CCD8"
  # Apoyo derivado (tierra / oliva), solo para estados confirmados
  salvia: "#4E6350"
  salvia-suave: "#E3E8DC"
  # Semánticos
  error: "#B3261E"
  error-suave: "#FBE4E1"
  aviso: "#7A5200"
  aviso-suave: "#FBEFCF"

typography:
  display:
    fontFamily: Petrona
    fontSize: 72px
    fontWeight: 500
    lineHeight: 1.04
    letterSpacing: -0.02em
  h1:
    fontFamily: Petrona
    fontSize: 48px
    fontWeight: 500
    lineHeight: 1.1
    letterSpacing: -0.02em
  h2:
    fontFamily: Petrona
    fontSize: 36px
    fontWeight: 500
    lineHeight: 1.18
    letterSpacing: -0.015em
  h3:
    fontFamily: Petrona
    fontSize: 24px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: -0.01em
  card-title:
    fontFamily: Petrona
    fontSize: 22px
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: -0.005em
  lead:
    fontFamily: Archivo
    fontSize: 20px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  body:
    fontFamily: Archivo
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: 0
  body-sm:
    fontFamily: Archivo
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: 0
  caption:
    fontFamily: Archivo
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: 0.01em
  eyebrow:
    fontFamily: Archivo
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: 0.1em
  button:
    fontFamily: Archivo
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1
    letterSpacing: 0
  price:
    fontFamily: Archivo
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.01em

rounded:
  xs: 4px
  sm: 8px
  md: 10px
  lg: 14px
  pill: 9999px

spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 96px
  section-mobile: 64px

components:
  nav:
    backgroundColor: "{colors.piedra}"
    textColor: "{colors.pizarra-media}"
    typography: "{typography.body-sm}"
    height: 72px
  hero:
    backgroundColor: "{colors.piedra}"
    textColor: "{colors.pizarra}"
    typography: "{typography.display}"
  profile-option:
    backgroundColor: "{colors.papel}"
    textColor: "{colors.pizarra}"
    rounded: "{rounded.lg}"
    padding: 16px 18px
  button-primary:
    backgroundColor: "{colors.arcilla}"
    textColor: "{colors.on-arcilla}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 48px
    padding: 0 24px
  button-secondary:
    backgroundColor: transparent
    textColor: "{colors.tinta}"
    typography: "{typography.button}"
    rounded: "{rounded.md}"
    height: 48px
  button-text:
    backgroundColor: transparent
    textColor: "{colors.tinta}"
    typography: "{typography.button}"
  tag:
    backgroundColor: "{colors.papel}"
    textColor: "{colors.pizarra-media}"
    typography: "{typography.caption}"
    rounded: "{rounded.pill}"
    height: 24px
  experience-card:
    backgroundColor: transparent
    textColor: "{colors.pizarra}"
    rounded: "{rounded.lg}"
  presale-card:
    backgroundColor: "{colors.papel}"
    textColor: "{colors.pizarra}"
    rounded: "{rounded.lg}"
    padding: 24px
  progress:
    backgroundColor: "{colors.piedra-honda}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.pill}"
    height: 6px
  receipt:
    backgroundColor: "{colors.papel}"
    textColor: "{colors.pizarra}"
    rounded: "{rounded.lg}"
  faq-item:
    backgroundColor: transparent
    textColor: "{colors.pizarra}"
    typography: "{typography.card-title}"
  input:
    backgroundColor: "{colors.papel}"
    textColor: "{colors.pizarra}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    height: 48px
  footer:
    backgroundColor: "{colors.tinta-noche}"
    textColor: "{colors.on-noche-media}"
    typography: "{typography.body-sm}"
---

# Enosfera · Sistema de diseño

> Versión de trabajo para la landing y el prototipo. Es una mezcla propia: parte de la identidad que Enosfera ya tiene (tinta, piedra, arcilla, Petrona y Archivo) y la lleva a algo más estético y minimalista. Los ejemplos con personas, fincas y precios son ficticios y siempre se marcan como “Ejemplo ilustrativo”.

## Visión general

Enosfera tiene que sentirse como una mesa de cata bien puesta: papel cálido, una sola copa, buena luz. La interfaz no compite con el vino, con las fincas ni con las caras de quienes lo cuentan. Las fotos y los títulos llevan el peso emocional; todo lo demás (bordes, etiquetas, botones) baja el volumen.

**Características clave**
- **Papel, no pantalla.** El fondo por defecto es piedra `#F5F1EA`, nunca blanco puro. Las tarjetas y los campos usan papel `#FBFAF9`, apenas más claro, y se separan con líneas finas, no con sombras.
- **Dos voces tipográficas.** Petrona liviana (peso 500) para títulos y precios de portada; Archivo regular para todo lo que se lee y se toca. Una frase de apertura puede arrancar en Archivo 600 y seguir en Petrona, a un mismo tamaño.
- **Tinta marca, arcilla actúa.** La tinta `#143568` es el color de marca: títulos destacados, enlaces, logo, barras de progreso, bandas oscuras. La arcilla `#B94C32` aparece solo en el botón principal de cada zona y en un par de detalles chicos (el eyebrow en su versión oscura, el punto de “Últimos lugares”). Nunca hay dos acentos juntos.
- **Tres mundos de superficie en ritmo.** Piedra (base) → papel (tarjetas y campos) → noche `#0B1E3B` (preventas y footer). La alternancia ordena el scroll sin necesidad de ilustraciones.
- **Pocas cosas, mucho aire.** Secciones de 96 px de alto de aire en desktop, una sola idea por bloque, listas con líneas finas en vez de cajas.
- **Radio sutil.** 10 px en botones y campos, 14 px en tarjetas. Los pills quedan solo para etiquetas.
- **Movimiento casi invisible.** Aparición suave al hacer scroll con CSS e IntersectionObserver, nada de librerías, todo se apaga con “reducir movimiento”.

## Colores

### Marca y acento
| Token | Hex | Uso | Contraste |
|---|---|---|---|
| `tinta` | #143568 | Logo, enlaces, títulos destacados, barra de progreso, borde de selección | 10,7:1 sobre piedra |
| `tinta-hover` | #0F2950 | Hover de enlaces y botón secundario | — |
| `tinta-noche` | #0B1E3B | Banda oscura (preventas) y footer | 14,8:1 con texto piedra |
| `tinta-suave` | #DEE6F1 | Aviso informativo y fondo del hover del secundario | — |
| `arcilla` | #B94C32 | **Único acento.** Fondo del botón principal | 5,1:1 con texto blanco |
| `arcilla-hover` | #933A25 | Hover del botón principal y texto chico en arcilla (eyebrow, énfasis) | 7,0:1 sobre papel |
| `arcilla-pressed` | #7A2F1D | Botón principal presionado | — |
| `arcilla-suave` | #F9E6DD | Fondo de un aviso cálido; nunca de botón | — |
| `arcilla-clara` | #E9A98F | Eyebrow, números de pasos y una palabra en cursiva sobre la banda oscura. Nunca en botones | 8,3:1 sobre noche |

Regla de uso: la arcilla en tamaños de texto menores a 18 px se usa siempre en `arcilla-hover` (#933A25), porque `#B94C32` sobre piedra queda justo en 4,5:1.

### Superficies
| Token | Hex | Uso |
|---|---|---|
| `piedra` | #F5F1EA | Fondo de página |
| `papel` | #FBFAF9 | Tarjetas, campos, comprobante |
| `piedra-honda` | #ECE6DB | Pista de la barra de progreso, bloques hundidos, hover de filas |
| `hilo` | #E2DBCD | Líneas finas decorativas (1 px): separadores, bordes de tarjeta |
| `borde-campo` | #8F8472 | Borde de campos y de la opción de perfil sin elegir. 3,3:1 sobre piedra, cumple el mínimo para componentes |

### Texto
| Token | Hex | Uso | Contraste sobre piedra |
|---|---|---|---|
| `pizarra` | #1C2738 | Texto principal | 13,4:1 |
| `pizarra-media` | #3A4A5F | Texto secundario, navegación | 8,0:1 |
| `cuero` | #6F553C | Metadatos y notas chicas | 6,1:1 |
| `on-noche` | #F5F1EA | Texto sobre la banda oscura | 14,8:1 |
| `on-noche-media` | #C5CCD8 | Texto secundario sobre la banda oscura | 10,3:1 |

### Apoyo (derivado de las referencias de tierra y oliva)
- `salvia` #4E6350 / `salvia-suave` #E3E8DC: **solo** para estados que ya ocurrieron (“Preventa confirmada”, “Compra registrada”, meta alcanzada). 6,2:1 sobre papel. No es un segundo acento; no lleva botones.
- El resto de los semánticos (error `#B3261E`, aviso `#7A5200`) se mantienen como en la landing actual.

### Qué se simplifica respecto de la landing de hoy
La paleta completa de la landing (cuero, torrontés, jarilla, escalas de 100 a 900) sigue disponible en los archivos de la landing, pero la interfaz usa solo los tokens de arriba. Menos colores, menos decisiones.

## Tipografía

Familias: **Petrona** (serif, títulos) y **Archivo** (sans, todo lo demás), ambas de Google Fonts. Precios y cifras en Archivo con `font-variant-numeric: tabular-nums`.

| Rol | Familia | Desktop | Mobile | Peso | Interlineado | Tracking |
|---|---|---|---|---|---|---|
| Display (hero) | Petrona | 72 px | 40 px | 500 | 1,04 | -0,02 em |
| H1 | Petrona | 48 px | 34 px | 500 | 1,10 | -0,02 em |
| H2 (sección) | Petrona | 36 px | 28 px | 500 | 1,18 | -0,015 em |
| H3 | Petrona | 24 px | 22 px | 500 | 1,30 | -0,01 em |
| Título de tarjeta / FAQ | Petrona | 22 px | 20 px | 500 | 1,25 | -0,005 em |
| Lead | Archivo | 20 px | 18 px | 400 | 1,6 | 0 |
| Cuerpo | Archivo | 16 px | 16 px | 400 | 1,6 | 0 |
| Cuerpo chico | Archivo | 14 px | 14 px | 400 | 1,55 | 0 |
| Caption | Archivo | 12 px | 12 px | 500 | 1,35 | 0,01 em |
| Eyebrow | Archivo | 12 px | 12 px | 600 | 1,3 | 0,1 em, mayúsculas |
| Botón | Archivo | 15 px | 15 px | 600 | 1 | 0 |
| Precio | Archivo | 24 px | 22 px | 600 | 1,2 | -0,01 em |

**Principios**
- Los títulos van más livianos que en la landing actual (500 en vez de 700). Es lo que da el aire editorial; no hay que compensarlo con tamaño extra.
- Una palabra o frase del título puede ir en Petrona cursiva `tinta`. Una por pantalla, no más.
- Texto de lectura con un ancho máximo de 62 caracteres. Se usa `text-wrap: balance` en títulos y `pretty` en párrafos.
- Mayúsculas solo en eyebrows y etiquetas de campo, siempre con tracking abierto.
- Cuerpo nunca menor a 14 px; en mobile el cuerpo principal se queda en 16 px.

## Layout y espaciado

- **Unidad base**: 4 px. Escala: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96.
- **Contenedor**: ancho máximo 1120 px, márgenes laterales de 40 px en desktop y 20 px en mobile. Los textos de lectura usan una columna angosta (máx. 62 ch).
- **Aire entre secciones**: 96 px arriba y abajo en desktop, 64 px en mobile. El silencio vertical es parte del diseño: agrupa y marca el ritmo.
- **Interior de tarjetas**: 24 px (presale, comprobante), 0 px en la tarjeta de experiencia (la foto llega al borde y el texto cuelga debajo con 14 px de aire).
- **Grilla**: 3 columnas de tarjetas en ≥ 1024 px, 2 en ≥ 700 px, 1 en mobile. Gap de 32 px.
- **Puntos de corte**: 700 px y 1024 px.
- **Áreas táctiles**: mínimo 44 × 44 px.
- **Imágenes**: fotos reales de viñedo, mesa y copa; relación 4:3 en experiencias, 16:9 en preventas y cursos, 4:5 en la foto del hero. Se recortan con radio 14 px.

## Elevación y profundidad

Un solo escalón de sombra, y casi todo es plano. La profundidad la dan la foto, el cambio de superficie y las líneas finas.

| Nivel | Tratamiento | Uso |
|---|---|---|
| 0. Plano | Sin sombra. Separación por `hilo` (1 px) o por cambio de superficie | El 95 % de la interfaz |
| 1. Flotante | `0 0 0 1px rgba(11,30,59,.04), 0 2px 6px rgba(11,30,59,.05), 0 12px 28px rgba(11,30,59,.08)` | Solo hover de tarjeta de experiencia y menús desplegables |
| 2. Overlay | Velo `rgba(11,21,36,.56)` + tarjeta nivel 1 | Modal de postulación |

## Formas

- `xs` 4 px: barras, insignias internas.
- `sm` 8 px: fotos dentro de tarjetas con padding, chips de fecha.
- `md` 10 px: botones, campos, opciones del selector.
- `lg` 14 px: tarjetas, comprobante, fotos grandes.
- `pill`: **solo** etiquetas y la barra de progreso.
- Bordes de 1 px en `hilo` para decorar; 1 px en `borde-campo` para campos; 1,5 px en `tinta` para el estado elegido.

## Movimiento

Principios: sutil, corto, con sentido. Nada se mueve solo ni en bucle.

| Token | Valor | Uso |
|---|---|---|
| `dur-rapido` | 140 ms | Hover, foco, cambio de color |
| `dur-base` | 240 ms | Abrir/cerrar FAQ, estado elegido |
| `dur-lento` | 560 ms | Aparición al scroll |
| `ease` | `cubic-bezier(.2,.7,.2,1)` | Todo |

- **Aparición al scroll**: opacidad de 0 a 1 y desplazamiento de 12 px hacia arriba, una sola vez. Se hace con `IntersectionObserver` y la clase `.is-in`; sin GSAP ni Lenis.
- **Barra de progreso**: se llena una vez al entrar en pantalla (560 ms).
- **Hover de tarjeta**: la sombra de nivel 1 y la foto con zoom de 1,02. Sin saltos de layout.
- **Reducir movimiento**: con `prefers-reduced-motion: reduce` desaparecen desplazamientos, zoom y rellenos animados; el contenido aparece directo y todas las transiciones pasan a 0 ms.
- Si no hay JavaScript, todo el contenido queda visible (la clase `.js-anim` se agrega solo cuando existe `IntersectionObserver`).

## Accesibilidad

- Contraste AA en todos los pares de la tabla de colores. El texto de cuerpo supera 7:1.
- **Foco visible siempre**: `outline: 2px solid #143568; outline-offset: 3px`. Sobre la banda oscura, `#F5F1EA`. Reemplaza el halo celeste suave de la landing actual, que no llegaba a 3:1.
- Selector de perfil y FAQ operables con teclado (`aria-pressed`, `details/summary`).
- El estado nunca depende solo del color: elegido = borde grueso + tilde; error = texto + ícono; confirmado = texto + tilde.
- Las fotos decorativas llevan `alt` vacío; las que informan, una descripción corta.

## Componentes

### Navegación
Barra fija de 72 px sobre piedra, línea `hilo` abajo. Logo a la izquierda (aro tinta y líquido arcilla, palabra “enosfera” en minúsculas, Petrona 600). Enlaces en Archivo 500 de 14 px `pizarra-media`, sin subrayado; el activo se marca con una línea de 1 px de `tinta` a 6 px debajo del texto. A la derecha, un único botón principal “Sumate”. En mobile, los enlaces pasan a un menú de pantalla completa sobre piedra.

### Hero y selector de perfil
Composición en dos columnas: a la izquierda eyebrow (“Te damos la bienvenida”), título display en Petrona, lead en Archivo y el selector; a la derecha, una foto 4:5 con radio 14 px.
- **Selector de perfil**: grilla de 2 × 2 con las cuatro opciones (Productor, Sommelier, Creador de contenido, Disfruto el vino). Cada opción es un botón de papel con borde `borde-campo` de 1 px, radio 14 px, ícono de línea de 20 px, nombre en Archivo 600 y una línea de ayuda en `cuero`.
- Estado elegido: borde `tinta` de 1,5 px, tilde chica arriba a la derecha, `aria-pressed="true"`. Hover: borde `tinta`. No cambia el fondo.
- Debajo, un enlace de texto “Prefiero ver todo”.
- Acciones del hero: un botón principal (“Presentá tu proyecto”) y uno secundario (“Sumate como miembro”). Nunca más de dos.

### Botones
| Variante | Estilo | Cuándo |
|---|---|---|
| Principal | Fondo `arcilla`, texto blanco, radio 10 px, 48 px de alto, padding 0 24 px. Hover `arcilla-hover`, presionado `arcilla-pressed` | La conducta clave de la zona: postularse, reservar, comprar, acceder |
| Secundario | Transparente, borde de 1 px `tinta`, texto `tinta`. Hover fondo `tinta-suave` | Alternativa o acción repetida en listas |
| De texto | Sin caja, `tinta` 600 con flecha. Subrayado fino al hover | Acciones terciarias y enlaces dentro de tarjetas |
| Chico | 36 px de alto, padding 0 14 px, 14 px de texto (con área táctil extendida a 44 px) | Dentro de tarjetas |
| Deshabilitado | Fondo `piedra-honda`, texto `cuero` al 70 %, sin sombra | Falta completar datos |

Regla: **un solo botón principal por zona visible**. En una grilla de tarjetas, solo la destacada lleva el principal; las demás usan el botón secundario o de texto.

### Etiquetas
Pill de 24 px, fondo `papel` con línea `hilo`, texto Archivo 500 de 12 px en `pizarra-media` y un ícono de 13 px. Variantes: “Preventa” (fondo `tinta`, texto piedra), “Últimos lugares” (punto `arcilla` + texto `pizarra-media`), “Preventa confirmada” (`salvia-suave` con texto `salvia`), “Ejemplo ilustrativo” (borde `hilo`, texto `cuero`).

### Tarjeta de experiencia
Anatomía: la foto manda y el texto cuelga debajo, sin caja.
1. **Foto** 4:3, radio 14 px. Arriba a la izquierda, la fecha en un chip de papel (día en Petrona 22 px, mes en eyebrow). Arriba a la derecha, la etiqueta de estado si corresponde.
2. **Título** en Petrona 22 px y, abajo, “con Lucía Barrera” en `cuero`.
3. **Metadatos** en una línea o dos, con íconos de 16 px: día y hora, lugar.
4. **Cupo** visible: texto “Quedan 4 de 12 lugares” y una tira de 12 segmentos finos (los ocupados en `tinta`, los libres en `hilo`).
5. **Pie** separado por una línea `hilo`: a la izquierda “Precio final” en caption y el monto en Archivo 600 de 24 px; a la derecha, el botón.
- Hover: zoom 1,02 de la foto, sombra de nivel 1.
- El precio siempre dice “Precio final” e incluye el cargo por servicio; nunca se muestra un precio “desde”.

### Tarjeta de preventa con progreso
Tarjeta de papel con borde `hilo` y padding de 24 px, que puede ir sobre la banda oscura.
1. Etiqueta “Preventa” y, al lado, “Ejemplo ilustrativo”.
2. Título en Petrona 24 px y “de Finca Dos Acequias” en `cuero`.
3. Descripción corta de qué financia la preventa (1 o 2 líneas).
4. **Progreso**: cifra grande (“86” en Archivo 600 de 28 px) + “de 100 cajas de cantidad mínima”; barra de 6 px, pista `piedra-honda`, relleno `tinta`. Al alcanzar la meta, el relleno pasa a `salvia`.
5. Dos datos en pares: “Cierre de la preventa” y “Entrega estimada”.
6. Pie con “Precio final · caja de tres” y botón principal “Comprar en preventa”.
7. Aviso permanente, en `cuero`: “Una preventa, no una inversión.” Siempre visible, nunca en letra chica escondida.

### Comprobante digital
Papel `papel`, borde `hilo`, radio 14 px. Cabecera con ícono de recibo, eyebrow “Comprobante digital” y la etiqueta “Preventa confirmada”. Una línea punteada de 1,5 px (`borde-campo`) con dos muescas semicirculares a los costados separa la cabecera de los datos (producto, productor, a nombre de, código). Debajo, un trayecto vertical de tres pasos unidos por una línea fina: “Compra registrada”, “Preventa confirmada” y “Producto retirado”, con tilde `salvia` en los pasos cumplidos y círculo vacío en los pendientes. La nota al pie va sobre fondo `piedra-honda`: “Si llega a la cantidad mínima, retirás tu caja con este comprobante. Si no llega, se devuelve el 100 %.” Los datos del ejemplo son ficticios y se marcan.

### Preguntas frecuentes
Lista con líneas `hilo` entre ítems, sin caja ni fondo. Cada pregunta en Petrona 22 px, 68 px de alto mínimo, ícono de más cuya línea vertical se pliega hasta quedar en menos (240 ms), alineado a la derecha. Respuesta en Archivo 16 px `pizarra-media`, con 48 px de margen derecho. Un ítem abierto a la vez (`details name`). Foco: contorno de 2 px en `tinta`.

### Formulario de postulación
- Primero, una pregunta de tipo con dos opciones grandes (“Presento un proyecto” / “Quiero ser miembro”).
- Etiqueta arriba del campo en Archivo 600 de 14 px, campo de 48 px de alto, fondo `papel`, borde `borde-campo` de 1 px, radio 10 px. Placeholder en `cuero`.
- Foco: borde `tinta` y contorno de 2 px. Error: borde `error`, ícono y mensaje debajo (“Revisá este dato: falta la arroba del email”). Ayuda en 13 px `cuero`.
- Casilla de términos con área táctil de 44 px, tilde en `tinta`.
- Un solo botón principal al final: “Enviar postulación”. Debajo, una línea de confianza (“Te respondemos por email. No compartimos tus datos.”).

### Footer
Banda `tinta-noche` con texto `on-noche-media`. Arriba, logo en versión clara y una frase corta; en el medio, enlaces legales (“Términos y condiciones”, “Política de privacidad”) en 14 px con 44 px de alto táctil; abajo, una línea fina `rgba(245,241,234,.16)` y el copyright. Sin íconos de redes de colores: solo texto.

## Qué sí y qué no

### Sí
- Usar piedra como base y papel solo para tarjetas y campos.
- Dejar que una foto buena haga el trabajo de diez adornos.
- Mantener un solo botón arcilla por zona.
- Mostrar siempre “Precio final” y el cupo restante en las experiencias.
- Marcar todo dato inventado con “Ejemplo ilustrativo”.
- Separar con aire y con líneas de 1 px antes que con cajas y sombras.
- Respetar `prefers-reduced-motion` y probar todo con teclado.

### No
- No usar blanco puro como fondo de página ni negro puro en ningún lado.
- No usar arcilla en títulos, íconos decorativos, barras ni fondos de sección.
- No sumar un segundo color de acento; la salvia solo confirma, no invita.
- No apilar sombras ni degradados; no usar efectos de vidrio.
- No poner tarjetas dentro de tarjetas.
- No animar en bucle, ni parallax, ni cursores personalizados.
- No presentar una preventa como inversión ni prometer retorno económico.
- No usar fotos de stock con gente que no es de la comunidad sin aclararlo.

## Inspiración

Mezcla de ideas puntuales, no de estilos enteros. Ninguna marca aparece en la interfaz.

| Idea que tomamos | De dónde |
|---|---|
| Papel cálido como base en lugar de blanco; serif liviana y de alto contraste para los títulos; mucho silencio vertical entre secciones; tres “mundos” de superficie en ritmo (crema, tarjeta, banda oscura) | Oura |
| Paleta de tierra (oliva) usada solo como apoyo y nunca en botones; un único color de acción | Oura |
| Anatomía de la tarjeta: foto grande con esquinas redondeadas, chip de fecha sobre la foto, título corto, metadatos en pocas líneas y precio alineado al pie; una sola sombra que aparece al pasar el cursor | Airbnb |
| Mostrar el precio total (“Precio final”) y la disponibilidad sin letra chica | Airbnb |
| Listas separadas por líneas finas en lugar de cajas con borde; controles chicos y sobrios; frase de apertura que arranca en sans y sigue en serif; sin color en la interfaz fuera del acento | Anthropic |
| Jerarquía tranquila y botones rectangulares con radio chico (no pills); superficies suaves y tipografía legible, con un uso muy moderado de decoración | Notion |
| Identidad de base (tinta, piedra, arcilla, Petrona, Archivo), logo, textos y estructura de secciones de la landing actual | Enosfera |
