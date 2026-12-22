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
- **La portada dice qué es Enosfera**; después, qué se puede hacer: seguir anfitriones, aprender y apoyar proyectos (preventas), en ese orden y sin mezclarlos.
- **Se cuenta lo que se puede hacer, no lo que no es obligatorio.** Sin frases como "comprar es opcional".
- **Preventas con precio diferencial**: siempre más bajo que el del día en que el producto sale a la venta. Se presenta como apoyo a un proyecto mediante una compra anticipada, nunca como financiación ni inversión.
- **El título explica la plataforma**, no solo la idea de marca. "El mundo del vino en tus manos" queda arriba del título y en el pie.
- **Anfitriones se ve distinto:** encabezado y portada en azul noche y "anfitriones" junto al logo. Mismo sistema de diseño.
- **Una acción por página:** sumarse o postularse.
- **Menos campos para miembros:** nombre y apellido, email, cómo prefiere conectar (aprender o apoyar) y casilla legal. La provincia es opcional. La postulación conserva los datos que el equipo necesita para evaluar.
- **El negocio se explica con números:** una calculadora muestra el precio final, el cargo y las ventas.
- **Video de 32 segundos** debajo de la portada (`video/enosfera.mp4`), con música y sin voz. "Mirá cómo funciona" lo reproduce; no se descarga hasta que alguien le da play.
- **Sin cifras de comunidad ni testimonios** hasta tener reales. Los ejemplos no llevan aclaración: se sobreentiende.
- **Los links ya difundidos siguen sirviendo:** `?perfil=productor`, `vinoteca`, `sommelier` y `creador` llevan a `anfitriones.html` con sus UTM.

## Cómo se arma

Se edita en `fuente/` y se genera con:

```bash
python3 fuente/build.py
```

Así sale la propuesta: `noindex`, sin Analytics y con el formulario simulado (`?demo=error` muestra el error). `--produccion` agrega Analytics, los datos para compartir y el envío a la planilla.

En `fuente/build.py`: `APP_URL` es la dirección de la app (vacía, "Ingresar" lleva a pedir acceso) y `CARGO` es el cargo por servicio, que tiene que coincidir con el parámetro de la app.

## Botones de interés

"¿Y vos, cómo preferís conectar con tus anfitriones?" lleva al formulario y registra la elección:

- **Clic anónimo:** eventos `prefiere_aprender` y `prefiere_apoyar` en Analytics (Informes → Eventos). Solo en producción.
- **"Quiero ser anfitrión"**, al lado del formulario y no adentro para que nadie lo abandone por la mitad, lleva a `anfitriones.html` y registra `quiere_ser_anfitrion`.
- **Quien se suma:** la elección se guarda en la columna Intereses de la planilla ("Prefiere aprender sobre vino" o "Prefiere apoyar proyectos").
