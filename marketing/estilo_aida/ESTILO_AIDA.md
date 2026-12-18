# Estilo AIDA · identidad visual aprobada (Milzium Academy)

Aprobado por Adolfo el 18-dic-2026 para la página de venta y el test. Úsalo por defecto en toda pieza web nueva de Milzium (páginas de venta, tests, páginas de gracias, landing de eventos), salvo que pida otra cosa.

## Ingredientes
- **Fondo:** papel crema `#f5f0e6` (opcional: puntos sutiles). Tema claro, no oscuro.
- **Texto y bordes:** tinta `#12101a`. Todo con borde grueso (2.5–3 px) y **sombra dura** sin desenfoque (`6px 6px 0 tinta`).
- **Color de acción:** azul eléctrico `#2b4bff` (botones, enlaces, números destacados).
- **Énfasis:** lima `#d4ff24` como resaltador detrás de la palabra clave del titular y para bloques de dato grande.
- **Acento:** coral `#ff5d47` para urgencia, fecha y etiquetas. Verde `#0e9f6e` y violeta `#8a5cff` solo en gráficas.
- **Tipografía:** titulares en *Bricolage Grotesque* 800 (tracking apretado), texto en *Lato*.
- **Componentes:** tarjetas blancas con borde y sombra dura, botones que se hunden al presionar, píldoras, stickers inclinados 1–3°, marquesina negra con texto lima, etiquetas de etapa circulares.
- **Movimiento:** revelado de titulares palabra por palabra, tarjetas que entran con rebote, contadores; todo apagable con `prefers-reduced-motion`.

## Estructura de venta AIDA
1. **A · Atención:** promesa + fecha + cuenta regresiva real + tarjeta de oferta (producto principal con el bono estrella encima) + VSL con portada propia.
2. **I · Interés:** frases de dolor del cliente, puente ("no te falta una idea, te falta un primer paso"), agenda, pasos del método.
3. **D · Deseo:** antes/después, bono súper especial grande con su contenido, resto de bonos, cifras reales.
4. **A · Acción:** pila de oferta con precio, botón, preguntas frecuentes, quién eres, cierre.

## Reglas que siempre se mantienen
- Cero datos inventados: sin testimonios falsos, garantías o ingresos prometidos.
- Pixel de Meta `1246849171074771`: PageView en todas, ViewContent + InitiateCheckout (clic en `[data-buy]`) en la venta, Lead al enviar el formulario del test.
- Botones de compra con `data-buy`; un solo objeto CONFIG arriba del script (enlace Hotmart, precio, fecha del evento).
- Móvil primero: gutters de 16–20 px, sin scroll horizontal, botón fijo inferior en móvil.

## Archivos de referencia (hechos con este estilo)
- `marketing/sitio_aida/guia/index.html` → página de venta AIDA (archivo de plantilla).
- `marketing/sitio_aida/test/index.html` → test con el mismo estilo (se hizo con un bloque CSS que reemplaza el tema; la lógica no cambió).
- `marketing/estilo_aida/aida-tokens.css` → variables y componentes base listos para pegar.

## Cómo pedirlo en una sesión nueva
> "Usa el estilo AIDA de `marketing/estilo_aida/ESTILO_AIDA.md` para [pieza nueva], con el contenido [...]"
