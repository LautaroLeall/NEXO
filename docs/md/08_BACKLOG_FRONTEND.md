# NEXO — Backlog de Frontend (React + TypeScript)

**Versión 2.0 · 25 de noviembre de 2026**

**Para:** desarrollador. Documento de trabajo para programar la interfaz.

**Referencias:** marca y tokens en `01_BRANDING.md`; reglas de negocio en `02_DOCUMENTACION_FUNCIONAL.md`; arquitectura y convenciones en `03_DOCUMENTACION_TECNICA.md`; contrato de RPC en `09_BACKLOG_BACKEND.md`.

---

## 0. Cómo usar este backlog

- **ID:** `FE-NNN`. Cada historia indica su **dependencia de backend** (`BE-NNN`).
- **Tramo:** A (MVP demostrable), B (MVP completo para piloto pago), P (posterior).
- **Estimación:** días ideales de un solo desarrollador (d), incluyendo tests. Son estimaciones iniciales.
- **Prioridad:** P0 imprescindible · P1 importante · P2 deseable.
- **Trabajo por feature:** construir cada feature de punta a punta (BE + FE) antes de pasar a la siguiente.

### Reglas generales de implementación (valen para **todas** las historias)

1. **Mobile-first.** Se diseña y prueba primero a 360 px de ancho.
2. **Estados completos:** cada pantalla resuelve _cargando_, _vacío_, _error_ y _éxito_. Los vacíos tienen mensaje y botón de primera acción (copy en `01_BRANDING.md`).
3. **Marca:** colores, tipografías, radios y estados de `01_BRANDING.md`. Estados siempre con **texto + ícono**.
4. **Accesibilidad:** etiquetas en todos los campos, foco visible, navegación por teclado, contraste AA, áreas táctiles ≥ 44 px, `lang="es-AR"`.
5. **Datos:** nada llama a `supabase` desde una pantalla; todo pasa por hooks de TanStack Query en `features/*/api`.
6. **Validación:** esquemas Zod por formulario; los errores de servidor se traducen con `shared/lib/errors.ts`.
7. **Permisos:** guardas por rol y por _entitlement_, pero **la seguridad real es del servidor**.
8. **Fechas:** solo con `shared/lib/datetime.ts` (zona del negocio).
9. **Copy:** voseo, frases cortas, diccionario único `es-AR`.
10. **Sin actualización optimista** en marcación, publicación, aprobaciones y cierre.
11. **Tests:** unitarios para lógica, de componente para formularios y E2E (Cypress) para flujos críticos.

### Definition of Done (frontend)

Cumple criterios · estados vacío/carga/error · responsive 360 px a escritorio · accesible · test relevante · sin errores de consola · funciona con los 3 roles según corresponda · copy revisado · desplegado en staging.

---

## Resumen de estimaciones

| Épica                                        |                                      Tramo A |    Tramo B |
| -------------------------------------------- | -------------------------------------------: | ---------: |
| FE-0xx Fundación y sistema de diseño         |                                        8.5 d |          – |
| FE-1xx Acceso y onboarding                   |                                        6.0 d |          – |
| FE-2xx Configuración y equipo                |                                        9.0 d |          – |
| FE-3xx Horarios                              |                                        9.0 d |          – |
| FE-4xx Asistencia                            |                                       10.5 d |          – |
| FE-5xx Inicio, navegación, avisos, auditoría |                                        6.0 d |          – |
| FE-6xx Solicitudes                           |                                            – |      7.0 d |
| FE-7xx Reportes y cierre                     |                                            – |      6.0 d |
| FE-8xx Calidad, PWA y plan                   |                                        3.0 d |      6.5 d |
| **Total**                                    | **52.0 d** (de los cuales **42.0 d son P0**) | **19.5 d** |

> Son estimaciones iniciales de un solo desarrollador, probablemente **optimistas**: agregar 20 a 30 % de colchón para imprevistos, revisiones y soporte del piloto.

**Módulo Costos** (especificación en `10_MODULO_COSTOS.md`):

| Épica          |                                 Tramo C1 |   Tramo C2 |  Tramo C3 |
| -------------- | ---------------------------------------: | ---------: | --------: |
| FE-11xx Costos | **39.0 d** (de los cuales 31.5 d son P0) | **22.0 d** | **7.5 d** |

> Costos total frontend: **68.5 d**. Estimaciones iniciales, probablemente optimistas: agregar 20 a 30 % de colchón.

---

# Mapa de pantallas y rutas

| Ruta                                    | Pantalla                                                        | Rol                              | Tramo   |
| --------------------------------------- | --------------------------------------------------------------- | -------------------------------- | ------- |
| `/login`                                | Ingresar                                                        | Público                          | A       |
| `/registro`                             | Crear cuenta y negocio                                          | Público                          | A       |
| `/recuperar`                            | Recuperar contraseña                                            | Público                          | A       |
| `/invitacion/:token`                    | Aceptar invitación                                              | Público                          | A       |
| `/onboarding`                           | Asistente de primer uso                                         | Admin                            | A       |
| `/app/inicio`                           | Inicio (según rol)                                              | Todos                            | A       |
| `/app/equipo`, `/app/equipo/:id`        | Equipo y ficha                                                  | Admin/Encargado                  | A       |
| `/app/horarios`                         | Calendario                                                      | Admin/Encargado                  | A       |
| `/app/horarios/publicaciones`           | Historial de publicaciones                                      | Admin/Encargado                  | A       |
| `/app/asistencia`                       | Marcaciones y jornadas                                          | Admin/Encargado                  | A       |
| `/app/asistencia/inconsistencias`       | Inconsistencias                                                 | Admin/Encargado                  | A       |
| `/app/asistencia/correcciones`          | Bandeja de correcciones                                         | Admin/Encargado                  | A       |
| `/app/mi/horarios`                      | Mis horarios y equipo                                           | Empleado                         | A       |
| `/app/mi/marcaciones`                   | Mis marcaciones y horas                                         | Empleado                         | A       |
| `/app/notificaciones`                   | Notificaciones                                                  | Todos                            | A       |
| `/app/auditoria`                        | Historial de cambios                                            | Admin/Encargado                  | A       |
| `/app/configuracion/*`                  | Negocio, sucursales, sectores, puestos, usuarios, plan          | Admin                            | A       |
| `/app/solicitudes`                      | Bandeja de solicitudes                                          | Admin/Encargado                  | B       |
| `/app/mi/solicitudes`                   | Mis solicitudes                                                 | Todos                            | B       |
| `/app/reportes`, `/app/reportes/cierre` | Reportes y cierre                                               | Admin/Encargado                  | B       |
| `/app/costos`                           | Panel de Costos                                                 | Admin (encargado si se habilita) | C1 / C2 |
| `/app/costos/personas/:id`              | Costo de una persona y explicación                              | Admin                            | C1      |
| `/app/costos/reportes`                  | Reportes de costos y exportación                                | Admin                            | C1      |
| `/app/costos/presupuestos`              | Presupuestos y alertas                                          | Admin                            | C2      |
| `/app/asistencia/ausencias`             | Ausencias por clasificar                                        | Admin / Encargado                | C1      |
| `/app/configuracion/costos/*`           | Ajustes, reglas, adicionales, ausencias, vacaciones, plantillas | Admin                            | C1 / C2 |
| `/app/horarios` (con costo en vivo)     | Calendario con costo proyectado                                 | Admin / Encargado                | C2      |
| `/app/mi/estimacion`                    | Mi estimación del mes                                           | Empleado                         | C1      |

---

# ÉPICA FE-0xx — Fundación y sistema de diseño

### FE-001 — Proyecto base

**Tramo:** A · **P0** · **1 d**

Vite + React 19 + TypeScript estricto, Tailwind, ESLint, Prettier, alias de rutas, estructura feature-slice, `.env.example`, despliegue en Vercel con _preview_.

**Criterios**

- `npm run dev`, `build`, `lint`, `typecheck` y `test` funcionan.
- La estructura de carpetas coincide con el doc técnico (sección 4).
- El _preview_ se despliega en cada PR.

### FE-002 — Tokens de marca y tipografías

**Tramo:** A · **P0** · **0.5 d** · _FE-001_

Variables CSS y configuración Tailwind de `01_BRANDING.md`; fuentes Plus Jakarta Sans e Inter con `font-display: swap`; favicon y metadatos.

**Criterios**

- No existen colores "sueltos" fuera de los tokens.
- Los inputs usan 16 px de texto mínimo.
- Los números de horas usan `tabular-nums`.

### FE-003 — Cliente Supabase, tipos y manejo de errores

**Tramo:** A · **P0** · **1 d** · _BE-003_

Cliente único, tipos generados, `shared/lib/errors.ts` que traduce códigos (`ALREADY_OPEN`, `OVERLAP`, etc.) a mensajes en voseo, `QueryClient` con reintentos prudentes.

**Criterios**

- Ningún componente importa `supabase` directamente (regla de lint).
- Un error de red y un error de regla muestran mensajes distintos.
- La clave `service_role` no existe en el bundle.

### FE-004 — Ruteo, layouts y guardas

**Tramo:** A · **P0** · **1.5 d** · _FE-003_

React Router con rutas públicas, `/app/*` autenticadas, redirección según rol, guardas por rol y _entitlement_, selector de negocio activo (Zustand) cuando el usuario tiene varios.

**Criterios**

- Sin sesión, `/app/*` redirige a `/login` conservando la ruta de destino.
- Un empleado que abre una ruta de admin ve "No tenés acceso" (y el servidor igual rechaza).
- El negocio activo persiste durante la sesión.

### FE-005 — Componentes base (UI kit)

**Tramo:** A · **P0** · **2.5 d** · _FE-002_

Botón (primario/secundario/destructivo), Input, Select, Textarea, Checkbox, Selector de fecha/hora, Tarjeta, Badge de estado, Modal/Hoja inferior (móvil), Toast, Tabs, Tabla responsive (se vuelve lista de tarjetas en móvil), Paginación, Estado vacío, Esqueleto de carga, Banner de aviso, Diálogo de confirmación.

**Criterios**

- Cada componente documentado con ejemplos (Storybook o página interna `/dev/ui`). **Referencia visual y de código:** `01_BRANDING.md`, sección 8 y Anexo C (`StatusBadge` y `Button` listos para adaptar).
- Foco visible y navegación por teclado.
- Badge de estado: texto + ícono + color, con los 10 estados definidos en el manual de marca.
- Tests de componente para los controles de formulario.

### FE-006 — Utilidades de fecha y hora

**Tramo:** A · **P0** · **1 d** · _FE-001_

`datetime.ts`: formateo en zona del negocio, semana lunes a domingo, duración con cruce de medianoche, conversión local ↔ UTC, formato es-AR.

**Criterios**

- Pruebas unitarias para turno nocturno, cambio de mes y negocio con zona distinta a la del navegador.
- Un único módulo; lint prohíbe `new Date().toLocale…` fuera de él.

### FE-007 — Diccionario de textos es-AR

**Tramo:** A · **P1** · **0.5 d** · _FE-001_

Archivo de textos centralizado (estados, errores, vacíos, confirmaciones) según microcopy del manual de marca.

**Criterios**

- Los textos de estado salen de una sola fuente.

### FE-008 — Configuración de pruebas y CI frontend

**Tramo:** A · **P0** · **0.5 d** · _FE-001_

Vitest + Testing Library; Cypress configurado; job de CI con lint, typecheck, tests y build.

**Criterios**

- CI falla si falla cualquier paso.
- Cypress puede correr contra staging con usuarios de prueba.

---

# ÉPICA FE-1xx — Acceso y onboarding

### FE-101 — Registro (cuenta + negocio + términos)

**Tramo:** A · **P0** · **1.5 d** · _BE-104, BE-902_

Formulario en pasos: datos personales, datos del negocio (nombre, zona horaria por defecto Argentina), aceptación de términos y privacidad, confirmación de email.

**Criterios**

- No se puede continuar sin aceptar los términos (con enlace a los documentos).
- Mensajes claros de validación y de email ya registrado.
- Tras confirmar el email, el usuario llega al onboarding como admin.
- Funciona a 360 px.

### FE-102 — Login y cierre de sesión

**Tramo:** A · **P0** · **1 d** · _BE-101_

Email + contraseña, "mostrar contraseña", mensajes sin revelar si el usuario existe, protección contra envíos repetidos, cierre de sesión.

**Criterios**

- Tras login, redirige según rol.
- El cierre de sesión limpia el estado y las cachés de datos.
- Estado de error por límite de intentos.

### FE-103 — Recuperar y cambiar contraseña

**Tramo:** A · **P0** · **0.5 d** · _FE-102_

Solicitud por email, pantalla de nueva contraseña, indicador de requisitos.

**Criterios**

- No revela si el email existe.
- La nueva contraseña cumple la política configurada.

### FE-104 — Aceptar invitación

**Tramo:** A · **P0** · **1.5 d** · _BE-203_

Pantalla `/invitacion/:token`: valida la invitación, muestra el nombre del negocio y el rol, permite crear cuenta o ingresar si ya tiene.

**Criterios**

- Invitación vencida/usada/revocada muestra un mensaje claro y cómo pedir otra.
- Tras aceptar, la persona ve su inicio.
- Si ya tiene cuenta en otro negocio, se suma el nuevo sin perder el anterior.

### FE-105 — Asistente de primer uso (onboarding)

**Tramo:** A · **P1** · **1 d** · _FE-101, FE-201_

Pasos cortos: 1) sucursal y sectores, 2) sumar personas (manual o CSV), 3) crear la primera semana. Se puede saltar y retomar.

**Criterios**

- Un checklist visible en el inicio muestra qué falta.
- Al completar los 3 pasos desaparece.

### FE-106 — Selector de negocio

**Tramo:** A · **P2** · **0.5 d** · _FE-004_

Si el usuario pertenece a varios negocios, puede cambiar el negocio activo.

**Criterios**

- Al cambiar, se invalidan las cachés del negocio anterior.
- Nunca se mezclan datos de dos negocios en pantalla.

---

# ÉPICA FE-2xx — Configuración y equipo

### FE-201 — Estructura del negocio (sucursales, sectores, puestos)

**Tramo:** A · **P0** · **1.5 d** · _BE-105_

Tres pantallas de lista con alta/edición/desactivación en `/app/configuracion/*`.

**Criterios**

- Solo el administrador accede.
- No permite desactivar un elemento con personas activas sin avisar.
- Nombres únicos con mensaje de error claro.

### FE-202 — Listado de equipo

**Tramo:** A · **P0** · **1.5 d** · _BE-201_

Lista con búsqueda, filtros (sector, sucursal, estado), paginación; en móvil, tarjetas. Muestra nombre, puesto, sector, estado de cuenta (sin cuenta / invitado / activo).

**Criterios**

- Búsqueda y filtros funcionan en 360 px.
- El encargado solo ve su alcance.
- Estado vacío con botón "Sumá a tu primera persona".

### FE-203 — Alta y edición de empleado

**Tramo:** A · **P0** · **1.5 d** · _BE-201, BE-204_

Formulario con validación Zod; campos mínimos; mensaje cuando se alcanza el límite del plan.

**Criterios**

- No pide datos sensibles (sin DNI, domicilio ni salud).
- Muestra `LIMIT_REACHED` con explicación.
- Los cambios se reflejan en la lista sin recargar.

### FE-204 — Invitar y gestionar acceso

**Tramo:** A · **P0** · **1 d** · _BE-203, BE-202_

Botón de invitar (si hay email), reenviar, revocar; desactivar/reactivar persona con confirmación.

**Criterios**

- Al desactivar, el texto aclara que el historial se conserva.
- Estado visible: sin cuenta, invitado, activo, inactivo.

### FE-205 — Importación CSV

**Tramo:** A · **P1** · **1.5 d** · _BE-205_

Subida, plantilla descargable, vista previa con errores por fila, confirmación.

**Criterios**

- No escribe nada hasta confirmar (usa `dry_run`).
- Muestra filas con error y permite corregir y reintentar.
- Maneja archivos grandes sin congelar la pantalla.

### FE-206 — Ficha del empleado

**Tramo:** A · **P1** · **1 d** · _FE-202_

Datos, próximos turnos, últimas jornadas y estado; acciones según rol.

**Criterios**

- El empleado ve su propia ficha reducida en `/app/mi/perfil`.

### FE-207 — Usuarios y roles

**Tramo:** A · **P1** · **1 d** · _BE-107_

Lista de usuarios del negocio con rol, alcance del encargado (sectores/sucursales), cambio de rol.

**Criterios**

- No permite quitar el último administrador (el error es claro).
- Los cambios piden confirmación.

---

# ÉPICA FE-3xx — Horarios

### FE-301 — Calendario semanal (escritorio)

**Tramo:** A · **P0** · **2.5 d** · _BE-301_

Grilla persona × día (lunes a domingo) con turnos como barras; filtros por sucursal, sector y persona; navegación de semana; indicadores de borrador/publicado/modificado/cancelado.

**Criterios**

- Los turnos nocturnos se muestran en su día de inicio con indicación "termina al día siguiente".
- Los estados se distinguen por texto, ícono y estilo (borrador punteado).
- Renderiza con 35 personas × 7 días de forma fluida.
- Un encargado solo ve su alcance.

### FE-302 — Vista de día/semana en móvil

**Tramo:** A · **P0** · **1.5 d** · _FE-301_

Lista por día con selector de fecha horizontal; tarjetas de turnos; acción de crear.

**Criterios**

- Usable con una mano; sin scroll horizontal.
- Mismo estado y filtros que la vista de escritorio.

### FE-303 — Crear y editar turno

**Tramo:** A · **P0** · **1.5 d** · _BE-302_

Formulario/hoja inferior: persona, fecha, inicio, fin, pausa, sucursal, sector, nota. Muestra duración calculada.

**Criterios**

- Si fin ≤ inicio, indica que cruza la medianoche.
- Superposición: muestra el conflicto con texto ("Ya tiene un turno de 09:00 a 13:00") y no permite guardar.
- Cancelar turno pide confirmación y no lo borra.
- Si el turno es publicado, avisa que se notificará a la persona.

### FE-304 — Copiar semana

**Tramo:** A · **P1** · **1 d** · _BE-302_

Acción "Copiar semana anterior" con vista previa de qué se copia y qué se omite por conflicto.

**Criterios**

- Los turnos nuevos quedan como borrador.
- Informa cantidad copiada y omitida.

### FE-305 — Publicar cronograma

**Tramo:** A · **P0** · **1 d** · _BE-304_

Diálogo de resumen: período, cantidad de turnos, personas que serán avisadas, cambios respecto de la versión anterior. Confirmación explícita.

**Criterios**

- Texto: "Vas a avisar a N personas. ¿Publicamos la semana?".
- Tras publicar, el calendario muestra estado "Publicado" y versión.
- Si algo falla, no queda a medias (muestra error y permite reintentar).

### FE-306 — Historial de publicaciones

**Tramo:** A · **P1** · **0.5 d** · _BE-304, BE-306_

Lista de versiones con fecha, autor y cantidad de cambios; detalle con la "foto" de esa versión; quién vio y quién no.

**Criterios**

- La versión histórica no es editable.

### FE-307 — Horarios del empleado

**Tramo:** A · **P0** · **1 d** · _BE-304_

`/app/mi/horarios`: lista cronológica de sus turnos publicados, pestaña "Equipo" con quién trabaja cada día (solo nombre y puesto), botón "Visto" en cambios.

**Criterios**

- Solo muestra turnos publicados.
- No muestra email ni teléfono de compañeros.
- Un turno modificado se destaca con texto "Modificado".

---

# ÉPICA FE-4xx — Asistencia

### FE-401 — Pantalla de marcación (empleado)

**Tramo:** A · **P0** · **2 d** · _BE-402_

Botón grande "Marcar entrada" / "Marcar salida" según estado; muestra próximo turno y estado de la jornada; genera `client_event_id` antes de enviar y lo reutiliza en reintentos.

**Criterios**

- Mientras envía, el botón se deshabilita (evita doble toque).
- Éxito: "Entrada registrada a las 09:02" con la **hora devuelta por el servidor**.
- Falla de red: **"No se registró. Tocá Reintentar"**; el reintento no duplica.
- `ALREADY_OPEN` / `NO_OPEN_SESSION`: mensaje claro y estado actualizado.
- Sin turno asignado igualmente permite marcar y lo aclara.
- Funciona a 360 px y no requiere scroll para llegar al botón.

### FE-402 — Mis marcaciones y horas

**Tramo:** A · **P0** · **1.5 d** · _BE-408_

Lista por día de las jornadas propias con entrada, salida, duración y estado (En curso, Falta salida, Pendiente, Aprobada); totales por semana.

**Criterios**

- Muestra también las jornadas pendientes (comprobante del empleado).
- Las correcciones se ven con "antes → después" y el motivo.
- Botón "Pedir corrección" en cada jornada.

### FE-403 — Pedir corrección

**Tramo:** A · **P0** · **1.5 d** · _BE-405_

Formulario: tipo (agregar marcación, cambiar hora, anular), hora propuesta, motivo obligatorio. Estado de la solicitud visible.

**Criterios**

- La hora propuesta no puede estar en el futuro.
- El motivo es obligatorio y se limita en longitud.
- Se informa que el registro original se conserva.

### FE-404 — Panel de asistencia (admin/encargado)

**Tramo:** A · **P0** · **1.5 d** · _BE-408_

Tabla/lista por rango y filtros (persona, sector, estado); resalta jornadas con "Falta salida" y "Sin turno"; muestra origen (empleado / carga manual / corrección).

**Criterios**

- Columna de origen con texto e ícono.
- Paginación por cursor.
- Distingue visualmente datos originales y corregidos.

### FE-405 — Carga manual

**Tramo:** A · **P0** · **1 d** · _BE-404_

Formulario: persona, tipo, fecha y hora, **motivo obligatorio**.

**Criterios**

- Advierte si generaría una secuencia inválida (mensaje del servidor).
- Queda identificada como "Carga manual" con autor.

### FE-406 — Inconsistencias

**Tramo:** A · **P0** · **1 d** · _BE-403_

Bandeja de jornadas con falta de salida, salidas huérfanas y entradas duplicadas, con acción directa de resolver (carga manual o corrección).

**Criterios**

- El contador de pendientes aparece en el inicio.
- Resolver una inconsistencia la saca de la bandeja.

### FE-407 — Bandeja de correcciones

**Tramo:** A · **P0** · **1 d** · _BE-406_

Lista de correcciones pendientes con detalle "antes / después / motivo"; aprobar o rechazar (motivo obligatorio al rechazar) con confirmación.

**Criterios**

- Tras decidir, se actualiza la jornada y se notifica.
- Un error `INVALID_STATE` muestra "Esta corrección ya fue resuelta".

### FE-408 — Aprobación de jornadas

**Tramo:** A · **P1** · **1 d** · _BE-407_

Selección múltiple de jornadas cerradas para aprobar; deshacer mientras el período esté abierto.

**Criterios**

- Solo se pueden seleccionar jornadas cerradas.
- Muestra el resumen antes de confirmar.

---

# ÉPICA FE-5xx — Inicio, navegación, avisos y auditoría

### FE-501 — Navegación responsive

**Tramo:** A · **P0** · **1.5 d** · _FE-004_

Barra inferior en móvil (empleado: Inicio, Horarios, Marcar, Solicitudes, Perfil) y menú lateral en escritorio (admin: según el mapa de navegación). Campana de notificaciones con contador.

**Criterios**

- La acción "Marcar" siempre es accesible para el empleado.
- Menús ocultan lo que el rol no puede usar.
- Navegable por teclado.

### FE-502 — Inicio del administrador/encargado

**Tramo:** A · **P0** · **1.5 d** · _BE-408, BE-406_

Tarjetas: personal activo hoy, turnos de hoy, solicitudes y correcciones pendientes, inconsistencias, accesos rápidos a Horarios y Asistencia; checklist de onboarding si falta algo.

**Criterios**

- Cada tarjeta lleva a la acción correspondiente.
- Sin gráficos que no ayuden a actuar.
- Carga en < 2 s con datos reales de prueba.

### FE-503 — Inicio del empleado

**Tramo:** A · **P0** · **1 d** · _BE-402_

Próximo turno, botón de marcar (reutiliza FE-401), estado de la jornada, avisos recientes.

**Criterios**

- La acción principal es visible sin hacer scroll.
- Muestra "Todavía no tenés turnos publicados" cuando corresponde.

### FE-504 — Notificaciones

**Tramo:** A · **P0** · **1 d** · _BE-701_

Campana con contador en tiempo real (Realtime), pantalla de lista, marcar como leída, enlaces profundos.

**Criterios**

- Una notificación nueva aparece sin recargar.
- Solo ve las propias.
- Estado vacío amable.

### FE-505 — Historial de cambios (auditoría)

**Tramo:** A · **P1** · **1 d** · _BE-502_

Lista filtrable por entidad, persona y fecha, con texto legible ("Ana Pérez aprobó una corrección el 12/03 a las 10:15").

**Criterios**

- No muestra JSON crudo.
- Solo admin/encargado (alcance).

---

# ÉPICA FE-6xx — Solicitudes _(Tramo B)_

### FE-601 — Crear solicitud (empleado)

**Tramo:** B · **P0** · **2 d** · _BE-601_

Selector de tipo (cambio de turno, ausencia, franco, vacaciones, marcación olvidada, otra) y formulario específico. Para ausencias: **lista cerrada de motivos** y texto opcional con advertencia **"No escribas datos de salud…"**.

**Criterios**

- Fechas coherentes y validadas.
- Contador de caracteres (máx. 500).
- Tras enviar, la solicitud aparece como "Pendiente".

### FE-602 — Mis solicitudes

**Tramo:** B · **P0** · **1 d** · _BE-601_

Lista con estado, fechas y respuesta; cancelar si está pendiente.

**Criterios**

- Estados con texto e ícono.
- Mostrar el motivo cuando fue rechazada.

### FE-603 — Bandeja de solicitudes (admin/encargado)

**Tramo:** B · **P0** · **1.5 d** · _BE-603_

Pendientes e historial; detalle; aprobar/rechazar con confirmación y motivo si rechaza.

**Criterios**

- Filtros por tipo, persona y estado.
- Tras decidir, se actualiza el calendario y se notifica.

### FE-604 — Cambio de turno entre personas

**Tramo:** B · **P1** · **1.5 d** · _BE-604_

Elegir compañero, ver su disponibilidad, aceptar/rechazar desde la contraparte, aprobación del responsable.

**Criterios**

- La contraparte con conflicto no puede aceptar y ve el motivo.
- El responsable ve ambos turnos antes de aprobar.

### FE-605 — Bloques en el calendario

**Tramo:** B · **P0** · **1 d** · _BE-602_

Mostrar francos, ausencias y vacaciones como bloques; advertencia al asignar un turno en un bloque.

**Criterios**

- Cada tipo de bloque se distingue por texto, ícono y estilo.
- La advertencia explica el motivo en texto.

---

# ÉPICA FE-7xx — Reportes y cierre _(Tramo B)_

### FE-701 — Reporte de horas

**Tramo:** B · **P0** · **2 d** · _BE-801_

Selector de período y filtros; tabla por persona con horas planificadas, registradas, diferencia, pendientes e inconsistencias; encabezado con rango, filtros y fecha de generación.

**Criterios**

- Distingue horas pendientes y aprobadas.
- La diferencia se muestra sin calificarla como infracción.
- En móvil se convierte en tarjetas.

### FE-702 — Exportación

**Tramo:** B · **P1** · **1 d** · _BE-802_

Botón "Exportar CSV" que respeta los filtros; indicador de generación.

**Criterios**

- Descarga el archivo con el nombre `nexo-horas-AAAA-MM-DD.csv`.
- Solo visible si el plan lo incluye (`FEATURE_DISABLED` si no).

### FE-703 — Cierre y reapertura de período

**Tramo:** B · **P0** · **2 d** · _BE-803_

Estados Abierto / En revisión / Cerrado; checklist de lo que impide cerrar; cierre con confirmación; reapertura con motivo.

**Criterios**

- Lista qué jornadas lo bloquean con enlace a cada una.
- Al cerrar, muestra el reporte con fecha de corte.
- Reapertura exige motivo y queda visible.

### FE-704 — Reporte del empleado

**Tramo:** B · **P1** · **1 d** · _BE-801_

Horas propias por semana/mes en `/app/mi/marcaciones`.

**Criterios**

- Solo datos propios.

---

# ÉPICA FE-8xx — Calidad, PWA y plan

### FE-801 — Suite E2E de flujos críticos (Cypress)

**Tramo:** A (flujos A) / B (flujos B) · **P0** · **2 d (A) + 2 d (B)**

Flujos: registro → crear negocio → cargar equipo → armar y publicar semana → empleado ve y marca → correcciones → (B) solicitudes → reporte → cierre.

**Criterios**

- Se ejecuta en CI contra staging.
- Incluye un flujo con **dos negocios** que verifica que no se ven datos cruzados.
- Incluye falla de red al marcar (con interceptación) y reintento sin duplicar.

### FE-802 — Revisión de accesibilidad

**Tramo:** A · **P1** · **1 d**

Auditoría con axe y prueba manual de teclado y lector de pantalla en las 5 pantallas principales.

**Criterios**

- Sin errores críticos de axe.
- Todo flujo principal usable por teclado.

### FE-803 — Rendimiento

**Tramo:** B · **P1** · **1 d**

Code-splitting por ruta, revisión de bundle, imágenes y fuentes, prueba en 4G simulado.

**Criterios**

- Bundle inicial < 200 kB gzip.
- Pantallas comunes < 2 s en 4G simulado.

### FE-804 — Plan y límites

**Tramo:** B · **P1** · **1.5 d** · _BE-901_

Pantalla `/app/configuracion/plan` con plan actual, empleados activos vs. límite, funciones incluidas; avisos de límite.

**Criterios**

- Funciones no incluidas no aparecen como disponibles.
- Mensaje claro al llegar al límite.

### FE-805 — PWA instalable

**Tramo:** B · **P2** · **1 d**

Manifest, íconos 192/512 y _maskable_, _service worker_ solo de app shell, pantalla de instalación.

**Criterios**

- Instalación probada en Android (Chrome) e iOS (Safari).
- Sin offline de marcaciones: sin conexión, el botón muestra "Necesitás conexión para marcar".

### FE-806 — Páginas legales y de ayuda

**Tramo:** B · **P0** · **0.5 d**

Términos, privacidad, centro de ayuda corto y contacto de soporte, accesibles sin sesión.

**Criterios**

- Versionadas y enlazadas desde el registro y el pie.

### FE-807 — Pruebas de usabilidad

**Tramo:** B · **P0** · **0.5 d** (más tiempo de observación)

Sesiones con 3 a 5 personas (dueño, encargado, empleado) sobre las tareas centrales.

**Criterios**

- Un empleado marca entrada sin ayuda en < 30 s.
- Un administrador arma y publica una semana de 10 personas en < 10 min.
- Los hallazgos se cargan al backlog.

---

# ÉPICA FE-11xx — Costos (Tramos C1, C2, C3)

> Especificación y mockups en `10_MODULO_COSTOS.md`. Componentes y textos en `01_BRANDING.md` (secciones 8 y 10.9). **Todas las pantallas con importes llevan el rótulo permanente «Estimación».**
> Estados completos (vacío / carga / error), 360 px primero, accesibles, y **ningún importe visible si el usuario no tiene permiso**.

## Tramo C1 — Costos esenciales

### FE-1101 — Navegación, permisos y rótulo «Estimación»

**Tramo:** C1 · **P0** · **1.5 d** · _Depende de BE-1102_

Entrada «Costos» en el menú (según permisos y plan), guardas por permiso y _entitlement_, componente `EstimateBadge` y `EstimateNotice` reutilizables.

**Criterios**

- Quien no tiene permiso no ve el menú ni accede por URL (`COSTS_HIDDEN`).
- El rótulo y el aviso legal están en **todas** las pantallas con importes.
- Si el plan no incluye Costos, aparece el mensaje de función no incluida.

### FE-1102 — Asistente de configuración de Costos

**Tramo:** C1 · **P1** · **2 d** · _Depende de FE-1101_

Asistente de 6 pasos (moneda y reglas generales, cómo pagás, tarifas, recargos, ausencias, primer resultado) que se puede saltar y retomar.

**Criterios**

- No precarga porcentajes como si fueran obligatorios.
- Muestra el primer costo estimado al terminar.
- Se puede volver a cualquier paso desde Configuración.

### FE-1103 — Esquema de pago por persona

**Tramo:** C1 · **P0** · **3 d** · _Depende de BE-1103_

En la ficha: tipo (hora/día/mes), importe, vigencia, historial de cambios, tarifa horaria equivalente calculada y estado «Falta tarifa».

**Criterios**

- Cambiar una tarifa pide fecha de vigencia y motivo.
- El historial muestra quién, cuándo y antes/después.
- Se avisa de vigencias superpuestas (`RATE_OVERLAP`) con texto claro.
- Lista de personas sin tarifa vigente con acceso directo.

### FE-1104 — Constructor de reglas de pago

**Tramo:** C1 · **P0** · **4.5 d** · _Depende de BE-1104_

Pantalla de reglas (franja horaria, tipo de día, franco trabajado, hora extra por tramos), alcance, vigencia y prioridad, con **vista previa** del efecto sobre un ejemplo.

**Criterios**

- Franja que cruza la medianoche se muestra con texto claro.
- La vista previa usa el mismo motor y muestra la cuenta.
- Mensaje permanente: «Los valores los define tu negocio. NEXO no determina qué corresponde pagar».
- Desactivar una regla no la borra.

### FE-1105 — Adicionales, beneficios y descuentos

**Tramo:** C1 · **P0** · **3 d** · _Depende de BE-1105_

Gestión de ítems, asignación a negocio/puesto/persona, condiciones, y carga de ajustes manuales con motivo.

**Criterios**

- Las condiciones se explican en lenguaje claro.
- Un descuento muestra la advertencia de revisión profesional antes de guardarse.
- Los ajustes manuales exigen motivo.

### FE-1106 — Política de ausencias

**Tramo:** C1 · **P0** · **2 d** · _Depende de BE-1107_

Matriz editable categoría × avisó × justificada → efecto, factor y «cuenta como injustificada», con la matriz por defecto cargada.

**Criterios**

- Se entiende de un vistazo qué pasa en cada combinación.
- Texto: «Clasificar una ausencia es una decisión administrativa de tu negocio».
- Cambios con confirmación.

### FE-1107 — Ausencias por clasificar

**Tramo:** C1 · **P0** · **2.5 d** · _Depende de BE-1108_

Bandeja con los turnos sin marcación ni ausencia; formulario rápido de categoría, ¿avisó?, ¿justificada? y nota (con aviso de no escribir datos de salud) o «Trabajó».

**Criterios**

- Se puede clasificar varias en pocos toques desde el celular.
- El contador de pendientes aparece en el inicio.
- Muestra el efecto en el pago **antes** de confirmar (solo si el usuario ve costos).

### FE-1108 — Vacaciones y francos

**Tramo:** C1 · **P1** · **3 d** · _Depende de BE-1109_

Tabla de días por antigüedad, saldo por persona, ajustes con motivo y conteo de francos semanal y mensual.

**Criterios**

- El saldo se rotula como informativo.
- Sin fecha de ingreso, avisa que no puede calcular.
- Los días de la tabla los carga el negocio; no hay valores precargados.

### FE-1109 — Ajustes generales de Costos

**Tramo:** C1 · **P0** · **2 d** · _Depende de BE-1101_

Moneda, divisores, horas por día, inicio de semana, política de combinación (con ejemplo que muestra la diferencia), tolerancia, autorización de extras, costo del empleador y provisiones, visibilidad para encargados y empleados.

**Criterios**

- La política de combinación se explica con el ejemplo de $100.000 / $105.000 / $110.000.
- Los porcentajes de provisiones y costo del empleador se rotulan «configurados por el negocio».
- Cambiar la visibilidad pide confirmación y queda auditado.

### FE-1110 — Panel de Costos (base)

**Tramo:** C1 · **P0** · **3.5 d** · _Depende de BE-1113_

Tarjetas: costo del mes (con proyección), costo por hora trabajada, horas extra, ausentismo; barras por sector y sucursal; selector de período y de base de cálculo.

**Criterios**

- Siempre indica base, período y «Estimación».
- Cada tarjeta lleva al detalle.
- Funciona a 360 px con tarjetas apiladas.

### FE-1111 — Costo de una persona y «¿por qué cuesta esto?»

**Tramo:** C1 · **P0** · **3.5 d** · _Depende de BE-1112_

Vista por hora, día y mes; tabla de líneas (concepto, horas, tarifa, multiplicador, regla, importe); al tocar una línea se ve la fórmula y los turnos/jornadas de origen.

**Criterios**

- El total coincide con el reporte.
- Las líneas no aplicadas (por ejemplo presentismo) muestran el motivo.
- Rótulo «Estimación» visible.

### FE-1112 — Reportes y exportación

**Tramo:** C1 · **P0** · **3 d** · _Depende de BE-1113, BE-1114_

Reportes por persona, sector, sucursal, hora/día/semana/mes, horas extra y ausentismo; exportación CSV y reporte para el contador.

**Criterios**

- Se exporta con los filtros activos.
- Solo ve «Exportar» quien tiene permiso.
- El archivo lleva el texto de estimación y la fecha de generación.

### FE-1113 — Mi estimación del mes (empleado)

**Tramo:** C1 · **P1** · **2.5 d** · _Depende de BE-1115_

Pantalla móvil según el nivel que habilitó el negocio (apagado, horas, total, desglose), con el rótulo permanente.

**Criterios**

- Solo datos propios.
- Con «apagado» la sección no aparece.
- Texto: «Estimación con los datos cargados. Puede diferir de tu recibo».
- Accesible y legible a 360 px.

### FE-1114 — Calidad de Costos (accesibilidad, textos legales y E2E)

**Tramo:** C1 · **P0** · **3 d**

Revisión de accesibilidad, verificación de rótulos y textos, y flujos E2E: configurar → cargar tarifa → ver costo → clasificar ausencia → exportar → empleado ve su estimación.

**Criterios**

- Ningún importe aparece sin rótulo «Estimación».
- E2E con encargado sin permiso verificando que no ve montos.
- E2E con dos negocios sin datos cruzados.

## Tramo C2 — Costos que hacen la diferencia

### FE-1115 — Calendario con costo en vivo

**Tramo:** C2 · **P0** · **4.5 d** · _Depende de BE-1118, FE-301_

Barra de costo proyectado, presupuesto y desvío; costo por día y por persona; insignias de horas extra; actualización inmediata al crear, mover o borrar turnos; vistas por sector y sucursal.

**Criterios**

- Se actualiza en menos de 300 ms con 35 personas.
- Sin permiso, no se muestran montos (se oculta la barra).
- Las insignias describen el hecho («proyecta 6 h extra»).
- Usa el mismo paquete de motor que el servidor.

### FE-1116 — Simulador y escenarios

**Tramo:** C2 · **P1** · **3.5 d** · _Depende de BE-1120_

Mostrar la diferencia de costo al arrastrar o agregar un turno, duplicar la semana como escenario y comparar versiones.

**Criterios**

- La diferencia aparece antes de soltar el turno.
- El escenario no se publica ni notifica.
- Comparación por persona y por día.

### FE-1117 — Presupuestos y alertas

**Tramo:** C2 · **P1** · **2 d** · _Depende de BE-1119_

Alta de presupuestos por negocio, sucursal o sector, tope de horas extra y preferencias de alertas.

**Criterios**

- Los textos de alerta describen el hecho, sin calificar.
- Se puede silenciar cada tipo.

### FE-1118 — Panel avanzado

**Tramo:** C2 · **P1** · **2.5 d** · _Depende de BE-1121_

Planificado vs. real con causas, tendencia de 6 meses, proyección a fin de mes y ausentismo por categoría.

**Criterios**

- Las causas suman el desvío total.
- Siempre muestra base y período.

### FE-1119 — Costos y cierre de período

**Tramo:** C2 · **P0** · **2 d** · _Depende de BE-1122, FE-703_

Mostrar costos congelados al cerrar, versiones tras la reapertura y bloqueo de recálculo en períodos cerrados.

**Criterios**

- «Costos del período cerrados el DD/MM. Reabrí para recalcular».
- Se puede ver cada versión.

### FE-1120 — Actualización masiva e importación de tarifas

**Tramo:** C2 · **P1** · **3 d** · _Depende de BE-1123_

Asistente: seleccionar personas, % o monto, vigencia y motivo; vista previa con impacto mensual; importación CSV con informe de errores.

**Criterios**

- Nada se aplica sin confirmar la vista previa.
- Errores por fila con posibilidad de corregir y reintentar.

### FE-1121 — Plantillas de reglas

**Tramo:** C2 · **P1** · **3 d** · _Depende de BE-1124_

Catálogo con fuente, vigencia, revisor y versión; aplicar como copia editable; aviso y comparación de nuevas versiones.

**Criterios**

- Se muestra siempre quién revisó y cuándo.
- Una nueva versión nunca se aplica sola.
- La copia indica si fue modificada.

### FE-1122 — Sugerencias de redistribución

**Tramo:** C2 · **P2** · **1.5 d** · _Depende de BE-1125_

Tarjetas con personas cerca de su tope y alternativas, con el ahorro estimado.

**Criterios**

- Aplicar una sugerencia pasa por la edición normal del turno.
- Nunca sugiere asignar a quien tiene franco o ausencia.

## Tramo C3 — Gestión avanzada

### FE-1123 — Ventas y costo laboral sobre ventas

**Tramo:** C3 · **P1** · **3 d** · _Depende de BE-1126_

Carga de ventas (manual o CSV) y KPI de costo laboral sobre ventas y ventas por hora trabajada.

**Criterios**

- Indica período y fuentes.
- Solo con permiso de costos.

### FE-1124 — Dotación objetivo y cobertura

**Tramo:** C3 · **P1** · **3 d** · _Depende de BE-1127_

Definir personas necesarias por franja y mostrar faltantes y excedentes en el calendario con su costo.

**Criterios**

- Los faltantes no bloquean publicar.
- Textos que describen el hecho.

### FE-1125 — Indicadores de rotación

**Tramo:** C3 · **P2** · **1.5 d** · _Depende de BE-1128_

Altas, bajas y rotación por período.

**Criterios**

- Sin datos individuales para quien no tiene permiso.

---

# ÉPICA FE-9xx — Posterior (referencia, no estimar todavía)

| ID     | Tema                                                                       |
| ------ | -------------------------------------------------------------------------- |
| FE-901 | Modo kiosco (tablet compartida, PIN personal)                              |
| FE-902 | ~~Preliquidación estimativa~~ — reemplazada por el módulo Costos (FE-11xx) |
| FE-903 | Adelantos                                                                  |
| FE-904 | Encuestas de clima                                                         |
| FE-905 | Acceso de profesionales externos                                           |
| FE-906 | NEXO Acompaña dentro de la app                                             |
| FE-907 | Alertas informativas                                                       |
| FE-908 | Modo oscuro                                                                |
| FE-909 | Consulta offline de horarios                                               |

---

# Anexo A — Estados y su representación

| Estado       | Color       | Ícono (Lucide)   | Texto         |
| ------------ | ----------- | ---------------- | ------------- |
| Borrador     | Información | `pencil-line`    | Borrador      |
| Publicado    | Éxito       | `calendar-check` | Publicado     |
| Modificado   | Atención    | `calendar-clock` | Modificado    |
| Cancelado    | Error       | `calendar-x`     | Cancelado     |
| En curso     | Información | `timer`          | En curso      |
| Falta salida | Atención    | `alert-triangle` | Falta salida  |
| Pendiente    | Atención    | `clock`          | Pendiente     |
| Aprobada     | Éxito       | `check-circle-2` | Aprobada      |
| Rechazada    | Error       | `x-circle`       | Rechazada     |
| Conflicto    | Error       | `alert-octagon`  | Superposición |

# Anexo B — Mensajes de error (códigos → texto)

| Código             | Mensaje                                                                         |
| ------------------ | ------------------------------------------------------------------------------- |
| `ALREADY_OPEN`     | Ya tenés una jornada abierta. Marcá tu salida primero.                          |
| `NO_OPEN_SESSION`  | No tenés una jornada abierta. Marcá tu entrada.                                 |
| `NOT_EMPLOYEE`     | No encontramos tu ficha en este negocio. Hablá con tu encargado.                |
| `OVERLAP`          | Esa persona ya tiene un turno en ese horario.                                   |
| `PERIOD_CLOSED`    | Ese período ya está cerrado. Pedile al administrador que lo reabra.             |
| `INVALID_STATE`    | Esto ya fue resuelto. Actualizá la pantalla.                                    |
| `LIMIT_REACHED`    | Llegaste al límite de personas de tu plan.                                      |
| `FEATURE_DISABLED` | Esta función no está incluida en tu plan.                                       |
| `INVITE_INVALID`   | La invitación venció o ya fue usada. Pedí una nueva.                            |
| `FORBIDDEN`        | No tenés permiso para hacer esto.                                               |
| red                | No pudimos conectarnos. Revisá tu conexión y probá de nuevo.                    |
| `NO_RATE`          | Falta cargar la tarifa de esta persona. Sin tarifa no podemos estimar su costo. |
| `RATE_OVERLAP`     | Esa vigencia se superpone con otra de la misma persona.                         |
| `RULE_INVALID`     | Revisá los datos de la regla: hay valores que no son válidos.                   |
| `COSTS_HIDDEN`     | No tenés acceso a los costos.                                                   |
| `RUN_FROZEN`       | Los costos de este período están cerrados. Reabrí el período para recalcular.   |

# Anexo C — Flujos E2E (Cypress)

| ID        | Flujo                                                                              |
| --------- | ---------------------------------------------------------------------------------- |
| E-01      | Registro → crear negocio → onboarding                                              |
| E-02      | Alta de empleado → invitación → activación                                         |
| E-03      | Armar semana → superposición bloqueada → publicar                                  |
| E-04      | Empleado ve su horario y da "Visto"                                                |
| E-05      | Empleado marca entrada y salida; el admin lo ve                                    |
| E-06      | Falla de red al marcar → reintento sin duplicar                                    |
| E-07      | Olvido de salida → corrección → aprobación → historial                             |
| E-08      | Encargado no ve ni edita fuera de su sector                                        |
| E-09      | Dos negocios: sin datos cruzados                                                   |
| E-10      | Empleado desactivado pierde acceso                                                 |
| E-11 (B)  | Solicitud de ausencia → aprobación → bloque en el calendario                       |
| E-12 (B)  | Cambio de turno entre dos personas                                                 |
| E-13 (B)  | Reporte → exportación → cierre de período → reapertura                             |
| E-14 (C1) | Configurar Costos → cargar tarifa → ver el costo de una persona con su explicación |
| E-15 (C1) | Regla de recargo nocturno y de domingo → el costo cambia como se espera            |
| E-16 (C1) | Ausencia por clasificar → avisó / justificada → efecto en el costo                 |
| E-17 (C1) | Un encargado sin permiso **no ve ningún importe** (pantalla, red y exportación)    |
| E-18 (C1) | El empleado ve «Mi estimación» solo si el negocio la habilitó y solo la propia     |
| E-19 (C2) | Mover un turno en el calendario → el costo proyectado cambia al instante           |
| E-20 (C2) | Superar el presupuesto → alerta → ajustar el horario                               |
| E-21 (C2) | Cerrar el período → costos congelados → reabrir → nueva versión                    |
