# Test de Producto Digital con fondo de túnel (Milzium Academy)

Pack para continuar el proyecto en otro chat.

## Qué contiene
| Archivo | Para qué sirve |
|---|---|
| `pagina-tunel.html` | La página COMPLETA y funcionando (0,6 MB, un solo archivo). Ábrela con doble clic en Chrome, Edge o Safari. |
| `fuente.html` | El código editable (72 KB): tu test con los cambios del túnel. Aquí se hacen los cambios. Lleva el marcador `<!--TUNEL_BUNDLE-->` donde se incrusta el túnel. |
| `tunel-fondo.js` | El túnel 3D ya empaquetado (513 KB). Define `TunelFondo.iniciar(...)`. No se edita. |

Para volver a generar la página completa: sustituye el marcador `<!--TUNEL_BUNDLE-->` de `fuente.html` por `<script>` + contenido de `tunel-fondo.js` + `</script>`. Usa una sustitución literal (nada de `String.replace` con texto, porque el JS contiene `$&` y se corrompe).

## Cómo está hecho
- El test (16 preguntas, 6 tarjetas de datos, formulario de nombre y correo, resultado por perfil) es el original, sin cambios de lógica.
- Fondo de túnel: `<canvas id="tunel">` fija detrás de todo. Se inicia así:
  `TunelFondo.iniciar({canvas, colores:{fondo,acento,acento2}, arquetipo:'neon', semilla:23, estaciones:SEQ.length+2, reducido:REDUCE, desplazamiento:.2})`
- Cada pantalla es una «estación» del túnel: `fly(i)` llama a `T.irA(i)`. Estación 0 = entrada; `pos+1` = pregunta o dato; `END = SEQ.length+1` = resultado, donde aparece la luz.
- `boost(f)` da un impulso de velocidad (al empezar y durante las pantallas de carga).
- En pantallas anchas (≥1100 px) el contenido va a la izquierda y el túnel se desplaza a la derecha (`desplazamiento`). En móvil el panel es más translúcido.
- Si falla WebGL, la página añade la clase `sin-gl` a `<html>` y vuelve al fondo de degradados.
- Arquetipos de túnel disponibles: `neon`, `organico`, `arquitectonico`, `industrial`, `cosmico`. `semilla` cambia el recorrido.

## Pendiente
1. `SALES_URL` (en `fuente.html`) apunta a un enlace provisional: poner la URL real de la página de venta.
2. `LEAD_WEBHOOK` apunta a una hoja de Google (Apps Script), pero la implementación debe tener «Quién tiene acceso: Cualquier persona»; con otro ajuste Google pide inicio de sesión y los datos se pierden.
3. Logo: se queda el emblema de anillos dorados. El resultado muestra una imagen de IA atmosférica por perfil (Coverr, `kling-image-o3`, 400 créditos cada una; incrustadas como WebP en `fuente.html`, objetos `IMG` e `IMGALT`; `IMGCAP` vacío = sin pie de foto). Las escenas literales más claras (`seedream-5-0-flash`, 200 créditos cada una) se guardan en `imagenes/v2-claras/` y sus taskId en `imagenes/imagenes-ia.json` (`escenas_claras`), por si se quieren recuperar. Quedan las ilustraciones vectoriales (`ILL`) como plan B si una imagen falla.
4. Probado con clics de punta a punta en escritorio y móvil (Chromium de pruebas). Falta probarlo en Safari/iPhone y en equipos modestos.

## El kit completo (por si hace falta el motor)
Repositorio: https://github.com/AdolfoMilzium/https-gitbuh.com-NVIDIA-SkillSpector  (rama `ccr-9b21def2-8ebof2`)
- Código del túnel: `motor/src/tunel-fondo.js`
- Empaquetar el túnel e incrustarlo: `npm run fondo-tunel -- proyectos/test-producto-digital/fuente.html`
- Fuente del test: `proyectos/test-producto-digital/fuente.html`

## Mensaje para pegar en el otro chat
> Continúo un proyecto: un test de producto digital de Milzium Academy con un túnel 3D de fondo (oro y azul). Te adjunto `fuente.html` (código editable, con el marcador `<!--TUNEL_BUNDLE-->`), `tunel-fondo.js` (el túnel ya empaquetado) y `pagina-tunel.html` (el resultado). El túnel se controla con `TunelFondo.iniciar({...})` y `irA(i)` por estaciones, como explica `LEEME-continuar.md`. No cambies la lógica del test salvo que te lo pida. Quiero seguir con: [escribe aquí lo que quieres cambiar].
> Si necesitas el motor: https://github.com/AdolfoMilzium/https-gitbuh.com-NVIDIA-SkillSpector (rama `ccr-9b21def2-8ebof2`, carpeta `motor/src` y `proyectos/test-producto-digital`).

## Guardado de leads (Google Sheets)
`LEAD_WEBHOOK` en `fuente.html` apunta a la implementación de Apps Script `AKfycbxB5I8q…/exec`. Estado: el acceso es público, pero el script aún debe tener la función `doPost` (código en el chat) y desplegarse como **Nueva versión**. Comprobación: un POST debe devolver `ok`, no «Script function not found: doPost».
