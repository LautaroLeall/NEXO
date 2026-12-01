# NEXO — Paquete de documentación

**Versión 2.2 · 28 de noviembre de 2026**

**Estado:** borrador de trabajo para ratificar entre los dos fundadores.

Este paquete reemplaza y reorganiza los 23 archivos originales en **10 documentos con una sola fuente de verdad por tema**, más la marca y los scripts para regenerar los PDF.

## Contenido

| N.º    | Documento                                   | Para qué sirve                                                                                            | Lector             |      PDF      | MD  |
| ------ | ------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------ | :-----------: | :-: |
| 01     | Manual de marca (ampliado)                  | Logo, color, tipografía, componentes, voz, microcopy, piezas de comunicación, legales, código             | Todos              | Sí (49 págs.) | Sí  |
| 02     | Documentación funcional (no técnica)        | Qué hace NEXO, reglas de dominio, roles, procesos, negocio                                                | Todos              |      Sí       | Sí  |
| 03     | Documentación técnica                       | Arquitectura, SQL, seguridad, pruebas, operación                                                          | Desarrollo         |      Sí       | Sí  |
| 04     | Documento interno de gestión                | Reparto, decisiones, plan, legal, riesgos, comercial                                                      | Los dos fundadores |      Sí       | Sí  |
| 05     | Ventas corto                                | Folleto de 2 páginas                                                                                      | Clientes           |      Sí       | Sí  |
| 06     | Ventas largo                                | Propuesta completa y programa piloto                                                                      | Clientes           |      Sí       | Sí  |
| 07     | Backlog general (desarrollo)                | Orden de trabajo, estimaciones, criterios del MVP                                                         | Desarrollo         |      Sí       | Sí  |
| 08     | Backlog de frontend                         | Historias `FE-NNN` completas                                                                              | Desarrollo         |      Sí       | Sí  |
| 09     | Backlog de backend                          | Historias `BE-NNN` completas                                                                              | Desarrollo         |      Sí       | Sí  |
| **10** | **Módulo Costos (especificación completa)** | Costo laboral estimado: reglas, ejemplos resueltos, motor, pantallas, datos, seguridad, legales y pruebas | Todos              |      Sí       | Sí  |

Carpetas:

```text
nexo-docs/
├─ md/            Los 10 documentos en Markdown (+ este README)
├─ pdf/           Los mismos en PDF con la marca aplicada
├─ branding/      Kit de marca: svg/, png/, social/, examples/, favicon, firma de mail, tokens
└─ build/         Scripts para regenerar los PDF y los activos de marca
```

## Orden de lectura

**Para entender el negocio:** 04 (resumen) → 02 → 06.

**Para construir:** 02 (reglas de dominio) → 10 (Costos) → 03 → 07 → 09 → 08.
**Para entender Costos:** 10, secciones 0, 5 y 6 (reglas y ejemplos resueltos).

**Para vender:** 05 → 06 → 04 (secciones 7, 8 y 13).

## Qué cambió respecto de la versión original

- **Una sola fuente de alcance** (`04_ADMIN_INTERNO.md`, sección 4).
- **13 contradicciones resueltas** (tabla en `04`, sección 3).
- **Persona "Empleado"** agregada; su beneficio (comprobante de horas) está en el centro de la propuesta.
- **Reglas de dominio** escritas (jornada, estados, turno cortado, olvidos, correcciones, cierre): marcadas **[VALIDAR RR. HH.]**.
- **Modelo de datos completo en SQL**, políticas RLS, funciones y catálogo de permisos.
- **Backlogs detallados** de frontend y backend con criterios de aceptación y estimaciones **realistas** (≈ 71 días de trabajo para lo imprescindible del Tramo A).
- **Marca completa (v2.1):** logo vectorizado con 8 versiones, paleta con contrastes verificados, tipografías, 34 ejemplos visuales de uso correcto e incorrecto, componentes de interfaz, biblioteca de textos, piezas para redes, papelería, legales y código listo (`StatusBadge`, `Button`).
- **Kit de marca listo para usar:** SVG, PNG, favicon, imágenes para Instagram, LinkedIn y OG, firma de mail.

## Novedad de la versión 2.2: módulo Costos

El producto ahora incluye el **costo laboral estimado** como módulo central: cuánto cuesta cada persona, turno, día y mes, con recargos, horas extra, adicionales, beneficios, ausencias (avisó / justificada) y vacaciones, **explicado línea por línea** y visible **antes de publicar el horario**.

- **No es liquidación de sueldos** ni emite recibos; todo importe se rotula «Estimación».
- **Neutral y configurable:** el negocio define sus reglas; NEXO no pregunta ni registra la situación registral de nadie y no existe un «modo sin reglas».
- **Esfuerzo realista:** C1 ≈ 80 días, C2 ≈ 42, C3 ≈ 15 (137 en total). Es más de lo que se estimó al principio para una versión mínima; ver `07` para el calendario y las palancas para recortar.
- **Validar antes de construir:** «Costos concierge» armado a mano durante el piloto (`04`, sección 6).

## Cosas que hay que hacer **antes** de usarlo con clientes

1. **Verificar el nombre "NEXO"** (búsqueda en el INPI, dominios, competencia).
2. **Cambiar los datos de contacto** de los PDF de ventas (hoy figuran los de Lautaro) editando `build/config.py` y regenerando.
3. **Revisión profesional** de lo legal, laboral y de datos personales. **Nada de esto está verificado** en este paquete, incluidas las referencias a la Ley 27.802 y el Decreto 407/2026 y los enlaces de organismos. **Todos los multiplicadores, divisores y porcentajes de los ejemplos de Costos son inventados para ilustrar; no son reglas legales.**
4. **Competencia y precios:** investigar alternativas y completar la planilla de economía (`04`, secciones 9 y 10). No hay precios inventados.
5. **Validar las reglas de dominio** con entrevistas reales y con la Lic. en RR. HH.

## Cómo regenerar los PDF

```bash
cd build
pip install reportlab pypdf fonttools cairosvg pillow   # requiere también poppler (pdftoppm)
python make_brand_assets.py   # regenera logos, PNG, redes y ejemplos en ../branding
python build_pdfs.py          # lee ../md y escribe ../pdf
```

El script usa las fuentes de `build/fonts/` (Plus Jakarta Sans e Inter, licencia OFL). La configuración (contacto, fecha, versión) está en `build/config.py`.

## Convenciones

- IDs estables: `FE-NNN`, `BE-NNN`, `DEC-NNN`, `ADR-NNN`, `T-NN`, `E-NN`.
- **[VALIDAR RR. HH.]**: regla de dominio pendiente de revisión.
- **[VERIFICAR]**: dato dependiente de una fuente o proveedor que debe comprobarse.

## Aviso

Este material es una base de producto, gestión y desarrollo. **No es asesoramiento jurídico, contable ni laboral.**
