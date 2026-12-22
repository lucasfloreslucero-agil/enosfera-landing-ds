# Enosfera · propuesta de landing para público general

Propuesta en revisión. Se ve en https://lucasfloreslucero-agil.github.io/enosfera-landing-ds/. La landing publicada sigue siendo https://enosfera.com.ar/ (repo `enosfera-perfiles`), que hoy sale de la rama `produccion` de este repo.

## Las páginas

| Página | Para quién | Qué tiene que lograr |
| --- | --- | --- |
| `index.html` | Público general | Que se entienda qué es Enosfera y que dejen su email |
| `anfitriones.html` | Bodegas, sommeliers y anfitriones | Que entiendan el negocio y se postulen |
| `ingresar.html` | Quien busca entrar | Pedir acceso mientras la app no está abierta |

## Decisiones

- **Quienes ofrecen algo son "anfitriones".** Los hay de tres tipos: bodegas y productores, sommeliers y docentes, y creadores de contenido.
- **La portada le habla a quien compra.** Quien vende tiene su propia página, con acceso desde el encabezado, el primer bloque, una sección y el pie.
- **Primero seguir, después elegir.** La página arranca por seguir a un anfitrión y explica qué es. Aprender y apoyar un proyecto (preventas) van como dos opciones separadas y opcionales.
- **Preventas con precio diferencial**: siempre más bajo que el del día en que el producto sale a la venta. Se presenta como apoyo a un proyecto mediante una compra anticipada, nunca como financiación ni inversión.
- **El título dice qué hacés**, no solo la idea de marca. "El mundo del vino en tus manos" queda arriba del título y en el pie.
- **Una acción por página:** sumarse o postularse.
- **Menos campos para miembros:** nombre, email y casilla legal. Intereses y provincia son opcionales. La postulación conserva los datos que el equipo necesita para evaluar.
- **El negocio se explica con números:** una calculadora muestra el precio final, el cargo y las ventas.
- **Video de 30 segundos** debajo de la portada (`video/enosfera.mp4`), con música y sin voz. "Mirá cómo funciona" lo reproduce; no se descarga hasta que alguien le da play.
- **Sin cifras de comunidad ni testimonios** hasta tener reales. Los ejemplos no llevan aclaración: se sobreentiende.
- **Los links ya difundidos siguen sirviendo:** `?perfil=productor`, `sommelier` y `creador` llevan a `anfitriones.html` con sus UTM.

## Cómo se arma

Se edita en `fuente/` y se genera con:

```bash
python3 fuente/build.py
```

Así sale la propuesta: `noindex`, sin Analytics y con el formulario simulado (`?demo=error` muestra el error). `--produccion` agrega Analytics, los datos para compartir y el envío a la planilla.

En `fuente/build.py`: `APP_URL` es la dirección de la app (vacía, "Ingresar" lleva a pedir acceso) y `CARGO` es el cargo por servicio, que tiene que coincidir con el parámetro de la app.
