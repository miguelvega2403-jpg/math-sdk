# ART_SPECS — Última Ronda

## Alcance y compatibilidad

La guía frontend de Stake Engine describe un canvas PixiJS/Svelte adaptable al viewport y el uso de `SpineProvider`, pero no fija tamaños oficiales en píxeles para símbolos, fondos o controles. Por eso, las medidas de este documento son **especificaciones de producción para este juego**, no requisitos oficiales del SDK. El layout deberá escalar con el canvas del SDK; no asumir que el arte se muestra a tamaño nativo.

## Convenciones de entrega

- **Viewport de referencia:** 1920×1080 px (16:9), composición centrada. Área segura: 96 px en los cuatro bordes.
- **Resolución de ilustración:** 2× el tamaño de presentación. El juego debe seguir siendo legible al reducirse para pantallas pequeñas.
- **Color:** RGB, perfil sRGB IEC61966-2.1. PSD de Photoshop por capas; fondos y elementos de interfaz con transparencia donde corresponda.
- **Spine2D:** entregar rig y atlas con animaciones nombradas exactamente `idle`, `win` y `anticipation`. `idle` y `anticipation` en loop; `win` de reproducción única. Animaciones a 24 fps. Los tres nombres se incluyen aunque un objeto decorativo use una pose estática para alguno de esos estados.
- **Organización sugerida:** `assets/art/source/` para `.psd`; `assets/art/spine/` para exportaciones Spine y atlas; `assets/art/ui/` para exportaciones de interfaz.
- **Nombres:** minúsculas, ASCII y `snake_case`; conservar el mismo identificador en PSD, rig y animaciones.
- Las dimensiones de presentación indicadas son objetivos de composición. El frontend puede escalarlas de forma proporcional usando el sistema responsive del SDK.

## Símbolos

Cada símbolo usa una celda de presentación de **160×160 px**, con margen transparente mínimo de 12 px. El lienzo de trabajo y la textura individual se entregan a **320×320 px** (2×).

| ID | Arte | Archivo fuente | Archivos de Spine/atlas | Animaciones |
|---|---|---|---|---|
| L1 | Recibo vencido | `symbol_l1_recibo_vencido.psd` | `symbol_l1_recibo_vencido.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| L2 | Cerilla torcida | `symbol_l2_cerilla_torcida.psd` | `symbol_l2_cerilla_torcida.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| L3 | Teléfono agrietado | `symbol_l3_telefono_agrietado.psd` | `symbol_l3_telefono_agrietado.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| L4 | Moneda mordida | `symbol_l4_moneda_mordida.psd` | `symbol_l4_moneda_mordida.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| H1 | Rosa de luto | `symbol_h1_rosa_de_luto.psd` | `symbol_h1_rosa_de_luto.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| H2 | Cuervo cobrador | `symbol_h2_cuervo_cobrador.psd` | `symbol_h2_cuervo_cobrador.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| H3 | Diente de oro | `symbol_h3_diente_de_oro.psd` | `symbol_h3_diente_de_oro.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| H4 | Corona empeñada | `symbol_h4_corona_empenada.psd` | `symbol_h4_corona_empenada.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| W | Campana del cobrador | `symbol_w_campana_del_cobrador.psd` | `symbol_w_campana_del_cobrador.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |
| S | Sello de embargo | `symbol_s_sello_de_embargo.psd` | `symbol_s_sello_de_embargo.json`, `symbols.atlas`, `symbols.png` | `idle`, `win`, `anticipation` |

Las imágenes de los diez símbolos se empacan en un atlas compartido de **2048×2048 px**. Los nombres `.json` indican exportación Spine JSON; confirmar la versión de Spine compatible con el runtime del proyecto antes de integrar los archivos. `idle` añade movimiento ambiental sutil; `win` enfatiza la silueta y el contorno; `anticipation` usa una pose o destello breve, sin cambiar la identidad del símbolo.

## Fondo y marco de rodillos

| Elemento | Tamaño fuente / exportación | Presentación de referencia | Archivos | Estados |
|---|---:|---:|---|---|
| Fondo panorámico | Base 3840×2160 px; atlas animado 2048×1024 px | 1920×1080 px | `bg_ultima_ronda.psd`, `bg_ultima_ronda.png`, `bg_neon_overlay.json`, `bg_neon_overlay.atlas`, `bg_neon_overlay.png` | Overlay `idle`: neón ambiental; `win`: pulso de luz cálido; `anticipation`: parpadeo localizado de letreros. |
| Marco de rodillos | 2048×2048 px, transparencia | 1024×1024 px | `reel_frame.psd`, `reel_frame.json`, `reel_frame.atlas`, `reel_frame.png` | `idle`: brillo tenue; `win`: destello breve en el borde; `anticipation`: segmentos del marco se encienden progresivamente. |

El área visible de rodillos debe conservar una ventana cuadrada de **800×800 px** en la composición de referencia, suficiente para cinco columnas y cinco filas. No colocar detalles importantes del fondo debajo de símbolos, contadores ni botones.

## Botones de interfaz

Los botones se diseñan a 2× su presentación de referencia. Los archivos Spine de botones comparten un atlas de **2048×2048 px** y clips `idle`, `win` y `anticipation`.

| Control | Archivo fuente | Exportación Spine | Tamaño fuente | Presentación | Estados |
|---|---|---|---:|---:|---|
| Girar | `ui_btn_spin.psd` | `ui_btn_spin.json` | 512×512 px | 256×256 px | `idle`: respiración; `win`: pulso de celebración; `anticipation`: halo pulsante. |
| Apuesta | `ui_btn_bet.psd` | `ui_btn_bet.json` | 512×192 px | 256×96 px | `idle`: reposo; `win`: destello de confirmación; `anticipation`: contorno pulsante. |
| Auto | `ui_btn_auto.psd` | `ui_btn_auto.json` | 512×192 px | 256×96 px | `idle`: reposo; `win`: destello de confirmación; `anticipation`: contorno pulsante. |
| Turbo | `ui_btn_turbo.psd` | `ui_btn_turbo.json` | 512×192 px | 256×96 px | `idle`: reposo; `win`: destello de confirmación; `anticipation`: contorno pulsante. |
| Compra de Bono | `ui_btn_bonus_buy.psd` | `ui_btn_bonus_buy.json` | 512×192 px | 256×96 px | `idle`: brillo de oferta; `win`: destello de confirmación; `anticipation`: halo pulsante. |
| Ajustes | `ui_btn_settings.psd` | `ui_btn_settings.json` | 256×256 px | 128×128 px | `idle`: reposo; `win`: destello de confirmación; `anticipation`: contorno pulsante. |
| Sonido | `ui_btn_sound.psd` | `ui_btn_sound.json` | 256×256 px | 128×128 px | `idle`: reposo; `win`: destello de confirmación; `anticipation`: contorno pulsante. |

Todos los botones deben incluir también poses `pressed` y `disabled` para interacción y bloqueo durante giros. Esas poses no sustituyen los tres clips solicitados. Mantener el texto editable y separado del arte siempre que el componente de UI permita renderizarlo con texto del juego.

## Paleta y dirección de arte

- **Asfalto y contornos:** carbón `#17151B`, tinta `#09090D`.
- **Neón principal:** magenta `#FF3D81`, cian `#39E6E6`, amarillo ácido `#F5F04A`.
- **Acentos de premio alto:** oro sucio `#E5AE48`, rojo deuda `#E84B3C`.
- Usar áreas oscuras amplias y acentos saturados puntuales; reservar el amarillo y el oro para lectura de premio, Wild y controles de acción.
- Ilustración 2D de formas grandes y siluetas claras, línea exterior oscura consistente, sombras recortadas y textura de impresión callejera moderada. Evitar ruido fino que se pierda al reducir los símbolos a 160×160 px.
- En Photoshop, separar contorno, color base, sombra, brillo y elementos móviles en capas con nombres claros para facilitar el rig en Spine2D. Mantener pivotes centrados y consistentes entre símbolos.
