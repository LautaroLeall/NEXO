# NEXO — Backlog de Backend (Supabase / PostgreSQL)

**Versión 2.0 · 25 de noviembre de 2026**

**Para:** desarrollador. Es el documento de trabajo para programar la base de datos, las funciones y los servicios.

**Referencias:** modelo, SQL y decisiones en `03_DOCUMENTACION_TECNICA.md`; reglas de negocio en `02_DOCUMENTACION_FUNCIONAL.md`; alcance en `04_ADMIN_INTERNO.md` (sección 4).

---

## 0. Cómo usar este backlog

- **ID:** `BE-NNN`. Agrupado por épica (`BE-0xx` fundación, `BE-1xx` negocio/permisos, etc.).
- **Tramo:** A (MVP demostrable), B (MVP completo para piloto pago), P (posterior).
- **Estimación:** días ideales de un solo desarrollador (d). Incluye tests. Son **estimaciones iniciales**, ajustar con la velocidad real.
- **Prioridad:** P0 imprescindible · P1 importante · P2 deseable.
- **Orden de implementación:** seguir el de las épicas, respetando dependencias.
- **Regla de oro:** toda tabla nace con RLS activada y **sin** policies; se escribe primero el test de aislamiento, después la policy.
- **Definition of Done (backend):** migración versionada · RLS + policies + test pgTAP · función con validación de tenant y permiso · auditoría si corresponde · tipos TS regenerados · pasa CI · documentado en este archivo si cambió el contrato.

### Convenciones de contrato (RPC)

- Todas las RPC reciben `p_business_id` y validan membresía y permiso **dentro** de la función.
- Errores con `errcode` estable y mensaje corto en español. Códigos usados por el frontend:

| Código             | Significado                                      |
| ------------------ | ------------------------------------------------ |
| `NOT_MEMBER`       | No pertenece al negocio                          |
| `FORBIDDEN`        | Falta permiso o alcance                          |
| `NOT_EMPLOYEE`     | No tiene ficha activa en el negocio              |
| `ALREADY_OPEN`     | Ya hay jornada abierta                           |
| `NO_OPEN_SESSION`  | No hay jornada abierta para marcar salida        |
| `OVERLAP`          | Turno superpuesto                                |
| `PERIOD_CLOSED`    | El período está cerrado                          |
| `INVALID_STATE`    | Transición de estado inválida                    |
| `LIMIT_REACHED`    | Límite del plan alcanzado                        |
| `FEATURE_DISABLED` | Función no incluida en el plan                   |
| `INVITE_INVALID`   | Invitación vencida, usada o inexistente          |
| `NO_RATE`          | La persona no tiene tarifa vigente en el período |
| `RATE_OVERLAP`     | Vigencias de tarifa superpuestas                 |
| `RULE_INVALID`     | Parámetros de una regla de pago inválidos        |
| `COSTS_HIDDEN`     | Sin permiso o visibilidad para ver costos        |
| `RUN_FROZEN`       | Corrida de costos congelada                      |

---

## Resumen de estimaciones

| Épica                                |                                      Tramo A |    Tramo B |
| ------------------------------------ | -------------------------------------------: | ---------: |
| BE-0xx Fundación y CI                |                                        4.0 d |          – |
| BE-1xx Negocio, membresías, permisos |                                        6.5 d |          – |
| BE-2xx Equipo e invitaciones         |                                        5.5 d |          – |
| BE-3xx Horarios y publicación        |                                        6.0 d |          – |
| BE-4xx Asistencia y correcciones     |                                        8.5 d |          – |
| BE-5xx Auditoría                     |                                        1.5 d |          – |
| BE-6xx Solicitudes y bloques         |                                            – |      5.0 d |
| BE-7xx Notificaciones                |                                        2.5 d |      2.0 d |
| BE-8xx Reportes y cierre             |                                            – |      5.0 d |
| BE-9xx Planes y operación            |                                        2.0 d |      3.5 d |
| BE-10xx Posterior                    |                                   referencia | referencia |
| **Total**                            | **36.5 d** (de los cuales **29.5 d son P0**) | **15.5 d** |

> Backend + Frontend del Tramo A suman **88.5 d** (71.5 d son P0). Ver `07_BACKLOG_GENERAL.md` para el calendario realista y las palancas para recortar. Estimaciones probablemente optimistas: agregar 20 a 30 % de colchón.

**Módulo Costos** (especificación en `10_MODULO_COSTOS.md`):

| Épica          |                                 Tramo C1 |   Tramo C2 |  Tramo C3 |
| -------------- | ---------------------------------------: | ---------: | --------: |
| BE-11xx Costos | **41.0 d** (de los cuales 35.0 d son P0) | **20.0 d** | **7.5 d** |

> Costos total backend: **68.5 d**. El motor de cálculo (BE-1110, BE-1111, BE-1117) concentra 13 d y es lo más riesgoso: se prueba con casos dorados.

---

# ÉPICA BE-0xx — Fundación y CI

### BE-001 — Inicializar proyecto Supabase y repositorio

**Tramo:** A · **P0** · **0.5 d**

Crear monorepo (`apps/web`, `supabase/`, `docs/`), `supabase init`, `config.toml`, `.env.example`, README de instalación local.

**Criterios**

- `supabase start` levanta Postgres, Auth y Studio en local.
- README permite a otra persona correr el proyecto en < 15 min.
- Ningún secreto en el repositorio.

### BE-002 — Pipeline de migraciones y semilla

**Tramo:** A · **P0** · **1 d** · _Depende de BE-001_

Estructura `supabase/migrations/NNNN_*.sql`, script `db:reset` (aplica migraciones + `seed.sql`), convención de nombres y regla de no editar migraciones aplicadas.

**Criterios**

- `supabase db reset` deja la base lista y con datos ficticios.
- La semilla crea 2 negocios, usuarios de cada rol y turnos de ejemplo (incluye uno nocturno y una jornada incompleta).
- Documentado el procedimiento de migración a staging y producción.

### BE-003 — CI con base de datos

**Tramo:** A · **P0** · **1.5 d** · _Depende de BE-002_

GitHub Actions: lint SQL (si aplica), levantar Supabase local, aplicar migraciones, correr pgTAP, generar tipos y verificar que no hay _diff_.

**Criterios**

- Un PR con una tabla sin RLS **falla** el CI.
- Un PR que cambia el esquema sin regenerar tipos **falla** el CI.
- Tiempo de pipeline < 10 min.

### BE-004 — Extensiones, tipos y utilidades base

**Tramo:** A · **P0** · **0.5 d** · _Depende de BE-002_

Migración `0001`: `pgcrypto`, `btree_gist`, enums (`app_role`, `shift_status`, etc.), función `forbid_mutation()`, función `set_updated_at()`.

**Criterios**

- Los enums coinciden con `03_DOCUMENTACION_TECNICA.md`.
- `forbid_mutation()` lanza excepción clara.

### BE-005 — Entornos y variables

**Tramo:** A · **P0** · **0.5 d**

Proyectos Supabase de staging y producción, secretos en Vercel/Supabase, documentación de variables.

**Criterios**

- Producción y staging tienen claves distintas.
- La `service_role` solo existe en el servidor/CI.

---

# ÉPICA BE-1xx — Negocio, membresías y permisos

### BE-101 — Perfiles y alta automática

**Tramo:** A · **P0** · **0.5 d** · _BE-004_

Tabla `profiles` + trigger `on auth.users insert` que crea el perfil. RLS: cada usuario ve y edita solo su perfil.

**Criterios**

- Al registrarse, existe un `profile` con el mismo `id`.
- Un usuario no puede leer el perfil de otro salvo compañeros del mismo negocio (vía vista limitada, ver BE-206).

### BE-102 — Negocios y membresías

**Tramo:** A · **P0** · **1 d** · _BE-101_

Tablas `businesses`, `memberships`, `manager_scopes`; índices; RLS.

**Criterios**

- Un usuario solo lee negocios donde tiene membresía activa.
- `unique(business_id, user_id)` impide duplicados.
- Un negocio no puede quedar sin al menos un `admin` activo (trigger).

### BE-103 — Tablas de permisos y funciones auxiliares

**Tramo:** A · **P0** · **1 d** · _BE-102_

`role_permissions` (sembrada con el catálogo), funciones `is_member`, `my_role`, `has_perm`, `my_employee_id`, `in_my_scope` (ver doc técnico, 6.1).

**Criterios**

- La matriz sembrada coincide con la del documento técnico (6.2).
- Todas las funciones usan `(select auth.uid())` y `set search_path = public`.
- Test: un encargado con alcance restringido devuelve `false` fuera de su sector.

### BE-104 — RPC `create_business`

**Tramo:** A · **P0** · **1 d** · _BE-102, BE-103_

Crea negocio, membresía `admin`, sucursal "Principal", entitlements del plan piloto y registra la aceptación de términos. Atómica.

**Criterios**

- Una sola llamada crea todo o nada.
- El creador queda como `admin` y no puede crear negocio sin aceptar términos.
- Audita la creación.

### BE-105 — Estructura del negocio (sucursales, sectores, puestos)

**Tramo:** A · **P0** · **1 d** · _BE-103_

Tablas `branches`, `departments`, `positions` con RLS; solo `business.manage` escribe; todos los miembros leen.

**Criterios**

- No se puede borrar si hay empleados asociados (se desactiva con `active = false`).
- Nombres únicos por negocio.

### BE-106 — Tests de aislamiento multiempresa (base)

**Tramo:** A · **P0** · **1 d** · _BE-102 a BE-105_

Suite pgTAP reutilizable: dados dos negocios A y B, comprobar que un usuario de A no puede `select/insert/update/delete` filas de B en **cada** tabla del esquema.

**Criterios**

- La suite recorre automáticamente todas las tablas con `business_id`.
- Se ejecuta en CI y falla si una tabla nueva no está cubierta.
- Incluye caso de usuario sin membresía y de membresía inactiva.

### BE-107 — Gestión de roles de membresía

**Tramo:** A · **P1** · **1 d** · _BE-103_

RPC `set_member_role`, `set_manager_scope`, `deactivate_membership`, `reactivate_membership`.

**Criterios**

- Solo `admin` puede cambiar roles.
- No se puede quitar el último admin.
- Al desactivar, el usuario pierde acceso a ese negocio en la siguiente consulta.
- Todo se audita.

---

# ÉPICA BE-2xx — Equipo e invitaciones

### BE-201 — Tabla `employees` y RLS por alcance

**Tramo:** A · **P0** · **1 d** · _BE-105_

Esquema según documento técnico; claves únicas compuestas `(business_id, id)`; RLS (`employees_select/insert/update`).

**Criterios**

- Admin ve todos; encargado solo su alcance; empleado solo su ficha.
- Sin policy de DELETE.
- Un empleado no puede apuntar a un puesto/sector/sucursal de otro negocio (FK compuesta o trigger).

### BE-202 — Desactivar y reactivar empleado

**Tramo:** A · **P0** · **0.5 d** · _BE-201_

RPC `deactivate_employee`, `reactivate_employee`. Desactivar también inactiva la membresía correspondiente.

**Criterios**

- El historial (turnos, marcaciones) permanece íntegro y visible para quienes corresponda.
- Una ficha reactivada conserva su historial.
- Se audita con motivo opcional.

### BE-203 — Invitaciones

**Tramo:** A · **P0** · **1.5 d** · _BE-201_

Tabla `invitations` (token aleatorio, se guarda solo el hash, vence a los 7 días, un solo uso). RPC `invite_employee`, `accept_invitation(token)`, `revoke_invitation`. Edge Function para el envío de mail.

**Criterios**

- Un token vencido, usado o revocado devuelve `INVITE_INVALID`.
- Al aceptar, se crea la membresía con el rol indicado y se vincula `employees.user_id`.
- Si el usuario ya existe, solo se agrega la membresía.
- Un usuario no puede aceptar una invitación dirigida a otro email.
- El mail se envía por Resend y el estado queda registrado.

### BE-204 — Límite de empleados por plan

**Tramo:** A · **P1** · **0.5 d** · _BE-201, BE-901_

Trigger/RPC que bloquea el alta si se supera `limit_value` del plan.

**Criterios**

- Alta bloqueada con `LIMIT_REACHED` y mensaje claro; no se corta el acceso de los existentes.

### BE-205 — Importación masiva de empleados

**Tramo:** A · **P1** · **1.5 d** · _BE-201_

RPC `import_employees(p_business_id, p_rows jsonb, p_dry_run boolean)`. Valida filas (nombre, apellido, puesto, sector, sucursal, email opcional) y devuelve errores por fila.

**Criterios**

- Con `dry_run = true` no escribe y devuelve un informe de errores/advertencias.
- Con `false` es atómica.
- Crea puestos/sectores inexistentes solo si se pide explícitamente.
- Detecta duplicados por email o código.

### BE-206 — Vista de "equipo" segura para empleados

**Tramo:** A · **P0** · **0.5 d** · _BE-201_

Vista `team_directory` (`security_invoker`) que expone solo nombre, puesto y sector de compañeros con turnos publicados; sin email ni teléfono.

**Criterios**

- Un empleado no puede ver email/teléfono de compañeros.
- Test de aislamiento incluido.

---

# ÉPICA BE-3xx — Horarios y publicación

### BE-301 — Tabla `shifts` con zona horaria y exclusión

**Tramo:** A · **P0** · **1.5 d** · _BE-201_

Tabla, trigger `shifts_compute_times`, restricción de exclusión (no superposición), índices, RLS por alcance.

**Criterios**

- Turno 22:00–06:00 queda con duración 8 h y `local_date` de inicio.
- Dos turnos superpuestos de la misma persona → `OVERLAP` (el segundo se rechaza).
- Turno cortado (11–15 y 19–23) permitido.
- Cambiar la zona horaria del negocio no recalcula turnos pasados sin acción explícita (documentar).
- Un turno no puede asignar un empleado de otro negocio.

### BE-302 — RPC de gestión de turnos

**Tramo:** A · **P0** · **1 d** · _BE-301_

`upsert_shift`, `cancel_shift`, `copy_week(p_business_id, p_from, p_to, p_employee_ids?)`.

**Criterios**

- `copy_week` crea turnos nuevos en estado borrador y reporta cuántos omitió por conflicto.
- Cancelar un turno publicado lo marca `cancelled` (no se borra) y deja constancia.
- Respeta alcance del encargado.

### BE-303 — Bloqueo por francos/ausencias _(parcial en A)_

**Tramo:** A (aviso) → B (bloques) · **P1** · **0.5 d** · _BE-301_

Función `check_time_off_conflicts` que, cuando existan bloques (BE-602), advierte al asignar un turno. En Tramo A queda preparada y devuelve vacío.

**Criterios**

- Interfaz estable para el frontend desde Tramo A.

### BE-304 — Publicación con versión y snapshot

**Tramo:** A · **P0** · **1.5 d** · _BE-302_

Tablas `shift_publications`, `shift_acknowledgements`; RPC `publish_schedule(p_business_id, p_start, p_end)`: pasa turnos `draft` → `published`, crea versión con `snapshot jsonb`, genera notificaciones.

**Criterios**

- La publicación guarda la foto exacta de los turnos del período.
- Publicar dos veces el mismo período crea la versión 2 y marca como "modificados" los turnos que difieren del snapshot anterior.
- Solo `shifts.publish` (admin, o encargado habilitado).
- Se notifica solo a los empleados afectados.

### BE-305 — Modificar turno publicado

**Tramo:** A · **P0** · **1 d** · _BE-304_

Trigger/RPC: al editar un turno `published`, se marca como modificado, se guarda el valor anterior en auditoría y se notifica a la persona afectada.

**Criterios**

- Se conserva el valor anterior.
- La persona afectada recibe aviso y puede dar "visto".
- Bloqueado si el período está cerrado (`PERIOD_CLOSED`).

### BE-306 — "Visto" del empleado

**Tramo:** A · **P1** · **0.5 d** · _BE-304_

RPC `acknowledge_publication(p_publication_id)` idempotente.

**Criterios**

- Un empleado solo puede dar "visto" a publicaciones que lo incluyen.
- Se puede consultar quién vio y quién no (admin/encargado).

---

# ÉPICA BE-4xx — Asistencia y correcciones

### BE-401 — Tabla `attendance_events` inmutable

**Tramo:** A · **P0** · **1 d** · _BE-201_

Esquema con `client_event_id` único, `occurred_at default now()`, `source`, `reason`; `revoke update, delete`; trigger `forbid_mutation`; **sin policies de escritura**.

**Criterios**

- `UPDATE` y `DELETE` fallan siempre (incluso con la clave de servicio de la app).
- `INSERT` directo desde el cliente falla; solo vía RPC.
- Si `source <> 'employee'`, `reason` es obligatorio.

### BE-402 — RPC `clock_in` / `clock_out`

**Tramo:** A · **P0** · **1.5 d** · _BE-401_

Según el doc técnico 7.2. Hora oficial del servidor; idempotencia; secuencia válida; asocia turno cercano si existe.

**Criterios**

- Dos llamadas con el mismo `client_event_id` → una sola fila, misma respuesta.
- Entrada con jornada abierta → `ALREADY_OPEN`.
- Salida sin entrada → `NO_OPEN_SESSION`.
- Empleado inactivo o sin ficha → `NOT_EMPLOYEE`.
- El cliente no puede fijar `occurred_at`.
- Marcar sin turno asignado funciona y queda sin `shift_id`.
- Rechaza si el período está cerrado.

### BE-403 — Vistas de eventos efectivos y jornadas

**Tramo:** A · **P0** · **1 d** · _BE-401_

`attendance_effective_events`, `work_sessions`, `orphan_out_events` (según doc técnico 5.5), con `security_invoker`.

**Criterios**

- Jornada nocturna calculada correctamente.
- Una jornada abierta > 16 h aparece como `missing_out`.
- Los eventos con override no aparecen en la vista efectiva.
- El umbral de 16 h se lee de configuración del negocio (con valor por defecto).

### BE-404 — Carga manual (`manual_punch`)

**Tramo:** A · **P0** · **1 d** · _BE-402_

Requiere `attendance.manual_entry` y alcance; motivo obligatorio; valida secuencia.

**Criterios**

- Queda con `source = 'manager'`, autor y motivo.
- No permite generar secuencias inválidas (dos entradas seguidas).
- Un encargado no puede cargar a personas fuera de su alcance.

### BE-405 — Correcciones: solicitud

**Tramo:** A · **P0** · **1 d** · _BE-403_

Tabla `attendance_corrections` + RPC `request_correction` (tipos `add_missing`, `edit_time`, `void`) con validaciones de coherencia.

**Criterios**

- El empleado solo puede pedir correcciones de **sus** marcaciones.
- `add_missing` no requiere evento original; los otros sí.
- La solicitud queda `pending` y **no altera** nada todavía.
- Notifica al responsable del alcance.

### BE-406 — Correcciones: decisión

**Tramo:** A · **P0** · **1.5 d** · _BE-405_

RPC `decide_correction(p_id, p_decision, p_reason)`. Al aprobar, en una sola transacción: crea evento nuevo (`source='correction'`), crea override del original si corresponde, vincula `resulting_event_id`, audita, notifica.

**Criterios**

- El evento original permanece sin cambios.
- La vista efectiva muestra el valor corregido.
- Rechazar exige motivo.
- Quien pidió la corrección no puede aprobarla si es el único con permiso (documentar excepción para admin único).
- Una corrección ya decidida no se puede volver a decidir (`INVALID_STATE`).
- Falla si el período está cerrado.

### BE-407 — Aprobación de jornadas

**Tramo:** A · **P1** · **1 d** · _BE-403_

Tabla `attendance_approvals` y RPC `approve_sessions(p_business_id, p_in_event_ids uuid[])`.

**Criterios**

- Solo jornadas cerradas dentro del alcance.
- Idempotente.
- Permite deshacer la aprobación mientras el período esté abierto (audita).

### BE-408 — Listado paginado de asistencia

**Tramo:** A · **P0** · **0.5 d** · _BE-403_

Función/vista paginada de jornadas por rango, empleado, estado, con total.

**Criterios**

- Siempre filtrado por negocio y rango.
- Empleado solo ve las suyas.
- Respuesta < 300 ms con 10 000 jornadas (prueba de carga).

---

# ÉPICA BE-5xx — Auditoría

### BE-501 — Tabla `audit_logs` de solo agregado y trigger genérico

**Tramo:** A · **P0** · **1 d** · _BE-004_

`audit_row_change()` aplicado a las tablas listadas en el doc técnico (5.7); `revoke update, delete`; índices.

**Criterios**

- Cualquier `INSERT/UPDATE/DELETE` en tablas auditadas genera fila con actor, `old_data`, `new_data`.
- Intentar modificar o borrar `audit_logs` falla.
- No se guardan tokens ni hashes de contraseña.

### BE-502 — Acceso a auditoría

**Tramo:** A · **P1** · **0.5 d** · _BE-501_

RLS: admin ve todo el negocio; encargado, su alcance; empleado, nada. Vista paginada filtrable por entidad, actor y fecha.

**Criterios**

- Un empleado recibe resultado vacío/denegado.
- Paginación por cursor.

---

# ÉPICA BE-6xx — Solicitudes y bloques _(Tramo B)_

### BE-601 — Tabla `requests` y RPC de creación

**Tramo:** B · **P0** · **1 d** · _BE-201_

Tipos: cambio de turno, ausencia, franco, vacaciones, marcación olvidada, otra. Categorías de ausencia en lista cerrada. Límite de 500 caracteres.

**Criterios**

- El empleado solo crea solicitudes propias.
- La categoría de ausencia debe pertenecer a la lista permitida.
- Fechas coherentes (`end >= start`).
- Notifica al responsable.

### BE-602 — Bloques `time_off_blocks`

**Tramo:** B · **P0** · **1 d** · _BE-601_

Tabla, RLS, y conexión con `check_time_off_conflicts` (BE-303).

**Criterios**

- Al asignar un turno sobre un día con bloque, la RPC devuelve una advertencia (no bloqueo duro, configurable).
- Los bloques se ven en el calendario para quienes corresponda.

### BE-603 — Decisión de solicitudes

**Tramo:** B · **P0** · **1.5 d** · _BE-601, BE-602_

`decide_request`: aprobar crea bloque o reasigna turnos; rechazar exige motivo; cancelar solo por el creador mientras esté pendiente.

**Criterios**

- Aprobación atómica y auditada.
- Estados válidos únicamente (`INVALID_STATE`).
- Notifica al empleado.

### BE-604 — Cambio de turno entre personas

**Tramo:** B · **P1** · **1 d** · _BE-603_

Flujo en dos pasos: la contraparte acepta (`respond_swap`), luego decide el responsable. Al aprobar, intercambia los turnos validando que no haya superposición ni bloqueos.

**Criterios**

- No se puede aceptar si la contraparte tiene conflicto.
- Si falla un paso, ningún turno cambia.
- Ambas personas son notificadas.

### BE-605 — Marcación olvidada como solicitud

**Tramo:** B · **P1** · **0.5 d** · _BE-406, BE-601_

Una solicitud `missed_punch` aprobada genera una corrección `add_missing` pendiente o directa (decisión del responsable).

**Criterios**

- Queda vinculada la solicitud y la corrección.

---

# ÉPICA BE-7xx — Notificaciones

### BE-701 — Tabla y generación de notificaciones

**Tramo:** A · **P0** · **1 d** · _BE-304_

Tabla `notifications`, función `notify(user_id, business_id, type, title, body, data)`, RLS (cada usuario ve las suyas), Realtime habilitado.

**Criterios**

- Un usuario solo lee y marca como leídas **sus** notificaciones.
- Las notificaciones se crean dentro de la misma transacción que el evento.
- `data` no contiene información sensible innecesaria.

### BE-702 — Envío de email (Edge Function)

**Tramo:** A · **P0** · **1.5 d** · _BE-701_

Función `send-notification-emails`: toma pendientes, respeta preferencias, envía con Resend, marca `sent/failed`, reintenta con _backoff_.

**Criterios**

- Un fallo de envío no bloquea la operación original.
- Hasta 5 reintentos y luego queda `failed` visible.
- No envía a usuarios inactivos.
- Plantillas con la marca de NEXO y enlace profundo.

### BE-703 — Preferencias de notificación

**Tramo:** B · **P1** · **1 d** · _BE-701_

Tabla `notification_preferences` y RPC para actualizarlas.

**Criterios**

- Cada tipo puede activarse/desactivarse por canal.
- Las notificaciones críticas (invitación, cambio de turno propio) no se pueden silenciar del todo en el canal in-app.

### BE-704 — Trabajos programados

**Tramo:** B · **P1** · **1 d** · _BE-403, BE-702_

`flag-missing-out` (cada 15 min), `expire-invitations` (diario), `schedule-reminder` (opcional).

**Criterios**

- `flag-missing-out` notifica una sola vez por jornada.
- Cada trabajo registra su ejecución y errores.

---

# ÉPICA BE-8xx — Reportes y cierre _(Tramo B)_

### BE-801 — Reporte de horas

**Tramo:** B · **P0** · **2 d** · _BE-403, BE-301_

RPC `hours_report(p_business_id, p_start, p_end, p_filters jsonb)` que devuelve por empleado: horas planificadas, registradas, diferencia, jornadas pendientes e inconsistencias; con metadatos (rango, filtros, fecha de generación, estado de validación).

**Criterios**

- Las jornadas que cruzan medianoche se atribuyen a la fecha de inicio.
- Distingue horas pendientes y aprobadas.
- Respeta alcance del encargado y que el empleado ve solo lo suyo.
- Probado con datos de un mes completo.

### BE-802 — Exportación CSV segura

**Tramo:** B · **P1** · **1 d** · _BE-801_

Edge Function o RPC que genera el CSV con encabezados, escapando celdas que empiecen con `=`, `+`, `-`, `@`.

**Criterios**

- Respeta permisos y filtros del reporte.
- Codificación UTF-8 con BOM para Excel.
- Test de inyección de fórmulas.

### BE-803 — Cierre y reapertura de período

**Tramo:** B · **P0** · **2 d** · _BE-407, BE-801_

Tabla `period_closures`, RPC `close_period` / `reopen_period(p_reason)`, trigger que bloquea cambios de asistencia y turnos en períodos cerrados.

**Criterios**

- No se puede cerrar con jornadas abiertas o sin aprobar (salvo exclusión explícita).
- Al cerrar se guarda `report_snapshot`.
- Tras cerrar, `clock_*`, correcciones y ediciones del período devuelven `PERIOD_CLOSED`.
- Reabrir exige motivo y queda auditado.

---

# ÉPICA BE-9xx — Planes y operación

### BE-901 — Planes y entitlements

**Tramo:** A (mínimo) / B · **P1** · **1.5 d**

Tablas `plans`, `business_entitlements`; función `has_feature(b, key)`; límites (empleados activos, sucursales). Plan `pilot` por defecto.

**Criterios**

- El frontend consulta un endpoint/vista de entitlements del negocio.
- Las RPC de funciones restringidas validan `has_feature` (`FEATURE_DISABLED`).
- Cambiar plan se hace por SQL/panel interno y se audita.

### BE-902 — Aceptación de términos

**Tramo:** A · **P0** · **0.5 d**

Tabla `terms_acceptances` (documento, versión, fecha); RPC `accept_terms`.

**Criterios**

- No se puede crear negocio sin aceptar la versión vigente.
- Se registra qué versión se aceptó.

### BE-903 — Backups y simulacro de restauración

**Tramo:** B (antes del piloto con datos reales) · **P0** · **1 d**

Activar backups, documentar el procedimiento y **ejecutar una restauración** en un proyecto de prueba.

**Criterios**

- Documento `docs/runbook-restauracion.md` con pasos y tiempo medido.
- Restauración probada y verificada (conteo de filas por tabla).

### BE-904 — Observabilidad

**Tramo:** B · **P1** · **1 d**

Logs estructurados con `request_id`, alertas de errores en Edge Functions, panel simple de salud.

**Criterios**

- Los logs no contienen tokens ni datos privados.
- Alerta si fallan envíos de email o trabajos programados.

### BE-905 — Revisión de seguridad previa al piloto

**Tramo:** B · **P0** · **1 d**

Checklist: RLS en todas las tablas, `service_role` ausente del frontend, headers, rate limits de Auth, MFA para admins, funciones `SECURITY DEFINER` revisadas, CSV, invitaciones.

**Criterios**

- Checklist firmado y guardado en `docs/`.
- Todos los puntos críticos en verde antes de cargar datos reales.

### BE-906 — Datos de prueba de carga

**Tramo:** A · **P2** · **0.5 d**

Script que genera 50 negocios × 35 empleados × 3 meses para medir consultas.

**Criterios**

- `EXPLAIN` de las 5 consultas principales revisado y documentado.

---

# ÉPICA BE-11xx — Costos (Tramos C1, C2, C3)

> Especificación completa en `10_MODULO_COSTOS.md`. **Orden recomendado:** Tramo A → C1 → resto del Tramo B → C2 → C3. C1 depende de los bloques de franco/ausencia/vacaciones (**BE-602**), no de la bandeja de solicitudes.
> **Regla de seguridad del módulo:** toda tabla nace con RLS y sin policies, el empleado **nunca** lee tablas de costos y ningún valor legal se codifica en el motor.

## Tramo C1 — Costos esenciales

### BE-1101 — Ajustes de costos del negocio

**Tramo:** C1 · **P0** · **1 d** · _Depende de BE-102, BE-103_

Tabla `cost_settings` (moneda, divisores, horas por día, inicio de semana, sábado desde, política de combinación, tolerancia, autorización de extras, costo del empleador, provisiones, modo de vacaciones, visibilidad para encargados y empleados) con valores por defecto del doc 10 y RLS por permiso.

**Criterios**

- Al crear un negocio no existe fila hasta que se entra a Costos; se crea con los valores por defecto.
- `manager_visibility = none` y `employee_visibility = off` por defecto.
- Cada cambio se audita con antes/después.
- Validaciones: divisores > 0, tolerancia ≥ 0, porcentajes ≥ 0.

### BE-1102 — Permisos de Costos

**Tramo:** C1 · **P0** · **0.5 d** · _Depende de BE-103_

Agregar al catálogo de `role_permissions`: `compensation.read/write`, `costs.read_all`, `costs.read_totals`, `costs.read_scope_persons`, `costs.export`, `pay_rules.write`, `absences.classify`, `self.estimate`; funciones auxiliares que combinan permiso + configuración de visibilidad.

**Criterios**

- La matriz sembrada coincide con la sección 3.3 del doc 10.
- Un encargado solo obtiene `costs.read_totals` o `costs.read_scope_persons` si la configuración lo habilita.
- Test pgTAP por cada permiso y rol.

### BE-1103 — Esquema de pago con vigencias

**Tramo:** C1 · **P0** · **2 d** · _Depende de BE-201, BE-1102_

Tabla `compensation_plans` con restricción de exclusión (sin superposición), RPC `set_compensation_plan` (cierra la vigencia anterior y crea la nueva) e historial legible.

**Criterios**

- Dos vigencias superpuestas de la misma persona → `RATE_OVERLAP`.
- Cambiar una tarifa exige fecha de vigencia y motivo.
- Nunca se pisa ni borra una vigencia: queda el historial.
- Solo `compensation.write` escribe; solo `compensation.read` lee; el empleado no lee.
- Se audita cada alta/cambio.

### BE-1104 — Reglas de pago

**Tramo:** C1 · **P0** · **2.5 d** · _Depende de BE-1101_

Tabla `pay_rules` (franja horaria, tipo de día, franco trabajado, hora extra por tramos), alcance (todo, puesto, sector, sucursal, persona), prioridad y vigencia; validación de `params` por esquema; RPC `upsert_pay_rule`, `deactivate_pay_rule` y `preview_rule`.

**Criterios**

- Parámetros inválidos → `RULE_INVALID` con mensaje claro (por ejemplo, tramos que se superponen).
- Una franja puede cruzar la medianoche.
- `preview_rule` devuelve el efecto sobre un ejemplo sin guardar.
- Una regla desactivada conserva su historial y no se borra.
- No se precarga ningún porcentaje «legal».

### BE-1105 — Adicionales, beneficios y descuentos

**Tramo:** C1 · **P0** · **2.5 d** · _Depende de BE-1103_

Tablas `pay_items`, `employee_pay_items` y `manual_adjustments`; cálculos (fijo por período, por día trabajado, por turno, % de la base, por hora, manual); condiciones (sin faltas injustificadas, máximo de llegadas tarde, horas mínimas, antigüedad).

**Criterios**

- Un adicional con condición no cumplida no suma y deja explicación.
- Un descuento exige motivo y muestra la advertencia de revisión profesional.
- Los ajustes manuales exigen motivo y quedan auditados.
- Se puede asignar un adicional a todo el negocio, a un puesto o a una persona, con importe propio.

### BE-1106 — Feriados y calendario del negocio

**Tramo:** C1 · **P0** · **1.5 d** · _Depende de BE-102_

Tabla `holidays` (nacionales informativos cargados por año y días propios del negocio), carga y edición por el administrador.

**Criterios**

- Los feriados nacionales se cargan como **informativos** y se marcan como «verificar cada año».
- El negocio puede agregar, quitar o ajustar los suyos.
- Un día puede ser feriado para una sucursal y no para otra.
- Se audita cada cambio.

### BE-1107 — Ausencias: datos y política

**Tramo:** C1 · **P0** · **2.5 d** · _Depende de BE-602, BE-1101_

Ampliar `time_off_blocks` (categoría, avisó, cuándo, justificada, quién, nota) y crear `absence_policies` (categoría × avisó × justificada → efecto, factor de descuento, cuenta como injustificada); matriz por defecto editable.

**Criterios**

- La matriz por defecto coincide con la del doc 10 (5.10) y se puede editar.
- La nota de justificación admite hasta 300 caracteres.
- Cambiar la política no reescribe cálculos congelados.
- Clasificar una ausencia queda auditado.

### BE-1108 — Bandeja de ausencias por clasificar

**Tramo:** C1 · **P0** · **1.5 d** · _Depende de BE-1107, BE-403_

RPC `list_unclassified_absences` (turnos publicados terminados sin ninguna marcación ni bloque) y `classify_absence` (categoría, avisó, justificada, nota) o «Trabajó» (genera una carga manual).

**Criterios**

- Solo lista turnos del alcance del usuario.
- Clasificar quita el turno de la bandeja y notifica si corresponde.
- Un turno ya clasificado no se puede volver a clasificar sin reabrir (`INVALID_STATE`).
- Respeta períodos cerrados.

### BE-1109 — Vacaciones y francos con saldo

**Tramo:** C1 · **P1** · **2.5 d** · _Depende de BE-602, BE-201_

Tablas `leave_entitlement_tiers` y `leave_adjustments`; función `leave_balance(employee, year)` (días que corresponden − tomados ± ajustes); conteo de francos por semana y mes.

**Criterios**

- La antigüedad sale de la fecha de ingreso de la ficha; sin fecha, se advierte.
- Los días que corresponden salen **solo** de la tabla que cargó el negocio.
- Los ajustes exigen motivo.
- El saldo es informativo y se muestra como tal.

### BE-1110 — Paquete del motor de cálculo (núcleo)

**Tramo:** C1 · **P0** · **6 d** · _Depende de BE-1103, BE-1104, BE-1106_

Paquete TypeScript puro `packages/cost-engine`: tarifa horaria equivalente, segmentación por día local y franja, tipo de día con prioridades, reglas de recargo, hora extra por tramos (diaria/semanal/mensual) y política de combinación, redondeo por línea, advertencias y explicación por línea.

**Criterios**

- Función pura y determinista, con `engineVersion`.
- Casos dorados G-01 a G-13, G-16 a G-19, G-26 a G-31 en verde.
- Turno nocturno que cruza medianoche, sábado→domingo y feriado correctos.
- Persona sin tarifa → advertencia, nunca un importe inventado.
- Cobertura de pruebas ≥ 90 % del paquete.

### BE-1111 — Motor: ausencias, vacaciones, adicionales y provisiones

**Tramo:** C1 · **P0** · **4 d** · _Depende de BE-1110, BE-1105, BE-1107, BE-1109_

Extender el motor: política de ausencias, descuentos, vacaciones según modo, adicionales con condiciones, beneficios, ajustes manuales, provisiones y costo del empleador.

**Criterios**

- Casos dorados G-14, G-15, G-20 a G-25 y G-28 en verde.
- Cada línea explica por qué se aplicó o no.
- Con `employer_cost_pct = 0` y sin provisiones no aparecen líneas de ese tipo.
- Mensual: prorrateo correcto ante cambio de vigencia.

### BE-1112 — Edge Function `compute-costs` y corridas

**Tramo:** C1 · **P0** · **3 d** · _Depende de BE-1111_

Función que valida JWT y permiso, carga datos con RLS, ejecuta el motor, guarda `cost_runs` y `cost_lines` (con `explain`) y devuelve el resultado. Bases: planificado, real y real aprobado.

**Criterios**

- Sin `costs.read_all` → `COSTS_HIDDEN`.
- No acepta `business_id` del cuerpo sin verificar membresía y permiso.
- El resultado indica la base, el período y la versión del motor.
- Tiempo < 5 s para un negocio de 35 personas y un mes.
- No registra importes en logs.

### BE-1113 — Reportes de costos (base)

**Tramo:** C1 · **P0** · **3 d** · _Depende de BE-1112_

RPC `cost_report` con costo por persona, sector y sucursal y por hora/día/semana/mes, horas extra y ausentismo; filtros y paginación.

**Criterios**

- Cada reporte devuelve rango, filtros, base, versión del motor y fecha de generación.
- El costo efectivo por hora se calcula con horas realmente trabajadas.
- Respeta visibilidad configurada para encargados.
- Probado con un mes completo de datos ficticios.

### BE-1114 — Exportación de costos

**Tramo:** C1 · **P1** · **1.5 d** · _Depende de BE-1113_

Edge Function `export-costs-csv` y reporte para el contador (horas por tipo y conceptos por persona), auditado y con escape de fórmulas.

**Criterios**

- Requiere `costs.export`.
- Celdas que empiezan con `=`, `+`, `-`, `@` salen escapadas.
- Incluye el texto «Estimación de gestión. No constituye liquidación de haberes».
- Cada exportación queda en la auditoría.

### BE-1115 — «Mi estimación» del empleado

**Tramo:** C1 · **P1** · **2 d** · _Depende de BE-1112_

Edge Function `my-estimate`: deriva la identidad del JWT, respeta el nivel de visibilidad (`off`, `hours`, `total`, `breakdown`) y devuelve solo datos propios.

**Criterios**

- Un `employee_id` enviado en el cuerpo se ignora.
- Con `off` devuelve `COSTS_HIDDEN`.
- Con `hours` no devuelve ningún importe.
- Nunca incluye datos de otras personas.
- Incluye siempre el texto de estimación.

### BE-1116 — Seguridad y privacidad de Costos

**Tramo:** C1 · **P0** · **2 d** · _Depende de BE-1103 a BE-1115_

Suite pgTAP y de integración para todas las tablas y funciones del módulo, auditoría de cambios y exportaciones, y revisión de logs.

**Criterios**

- Se cumplen los 6 tests de la sección 13 del doc 10.
- Toda tabla de costos tiene RLS (el test global T-18 la cubre).
- Los cambios de tarifa, reglas, políticas y visibilidad quedan en auditoría.
- Ningún log contiene importes.

### BE-1117 — Casos dorados del motor

**Tramo:** C1 · **P0** · **3 d** · _Depende de BE-1110, BE-1111_

Fixtures JSON de G-01 a G-34 con resultado esperado, ejecutados en CI y en el navegador/servidor para verificar determinismo.

**Criterios**

- Los 34 casos pasan en CI.
- El mismo input da el mismo output en Node y en el bundle del navegador.
- Un cambio del motor que altere un resultado dorado falla el pipeline y exige actualizar `engineVersion`.

## Tramo C2 — Costos que hacen la diferencia

### BE-1118 — Proyección del costo del horario

**Tramo:** C2 · **P0** · **3 d** · _Depende de BE-1112, BE-301_

Calcular el costo proyectado de turnos en borrador y publicados (base «planificado»), por día, persona, sector y sucursal; usable desde el navegador con el mismo paquete.

**Criterios**

- Caso dorado G-32 (ejemplo D) en verde.
- Actualización en menos de 300 ms al mover un turno (35 personas × 7 días).
- Respeta visibilidad: sin permiso no se obtienen montos.
- Marca horas extra proyectadas por persona.

### BE-1119 — Presupuestos y alertas

**Tramo:** C2 · **P0** · **2 d** · _Depende de BE-1118, BE-701_

Tabla `cost_budgets` (negocio, sucursal o sector; semana o mes; tope de horas extra) y generación de alertas en las notificaciones.

**Criterios**

- Alertas: presupuesto superado, extras sobre el tope, persona sobre su tope semanal, ausencias sin clasificar.
- Los textos describen el hecho sin calificarlo.
- Una alerta no se repite si no cambió la situación.
- Se puede silenciar por tipo en las preferencias.

### BE-1120 — Escenarios y simulador

**Tramo:** C2 · **P1** · **2.5 d** · _Depende de BE-1118_

Duplicar una semana como escenario (borrador) y comparar costo, horas extra y cobertura entre versiones; calcular el cambio de costo al agregar o mover un turno.

**Criterios**

- Un escenario no es visible para el equipo ni notifica.
- La comparación muestra diferencias por persona y por día.
- Convertir un escenario en la semana real lo publica por el flujo normal.

### BE-1121 — Reportes avanzados

**Tramo:** C2 · **P1** · **2.5 d** · _Depende de BE-1113, BE-1118_

Planificado vs. real con causas del desvío, tendencia de 6 meses, ausentismo por categoría, y proyección a fin de mes.

**Criterios**

- Caso dorado G-33 (ejemplo E) en verde.
- Las causas del desvío suman exactamente el desvío total.
- La proyección usa lo real hasta hoy más lo planificado restante.

### BE-1122 — Congelado al cerrar el período

**Tramo:** C2 · **P0** · **2 d** · _Depende de BE-803, BE-1112_

Integrar con `close_period`: al cerrar se calcula y congela una corrida (configuración y reglas incluidas); al reabrir se marca reemplazada y al volver a cerrar se genera una nueva versión.

**Criterios**

- Una corrida congelada no se puede modificar (trigger).
- Los reportes de períodos cerrados usan siempre el snapshot.
- Las versiones anteriores quedan consultables.
- Cambiar reglas o tarifas después **no** altera los períodos cerrados.

### BE-1123 — Actualización masiva e importación de tarifas

**Tramo:** C2 · **P1** · **3 d** · _Depende de BE-1103_

RPC `bulk_update_rates(preview/apply)` (porcentaje o monto fijo, selección, vigencia, motivo) e `import_rates(dry_run)` desde CSV.

**Criterios**

- La vista previa muestra antes/después por persona e impacto mensual.
- Aplicar crea nuevas vigencias (no pisa las anteriores).
- La importación informa errores por fila y es atómica.
- Todo queda auditado con motivo.

### BE-1124 — Plantillas de reglas

**Tramo:** C2 · **P1** · **3 d** · _Depende de BE-1104_

Tabla global `rule_templates` (fuente, vigencia, ámbito, revisor, versión), RPC `apply_rule_template` (copia editable), detección de nuevas versiones y comparación de cambios; sin aplicación automática.

**Criterios**

- Solo se publican plantillas con revisor, fecha de revisión y fuente.
- La copia queda marcada y se indica si fue modificada.
- Una nueva versión genera aviso y diferencias, nunca cambios automáticos.
- Sin plantillas el módulo funciona igual.

### BE-1125 — Sugerencias de redistribución

**Tramo:** C2 · **P2** · **2 d** · _Depende de BE-1118, BE-602_

Detectar personas cerca de su tope y personas con horas disponibles (sin ausencias ni francos) y proponer movimientos con su efecto en el costo.

**Criterios**

- Las sugerencias nunca modifican turnos solas.
- No proponen asignar a personas con franco o ausencia.
- Cada sugerencia muestra el ahorro estimado.

## Tramo C3 — Gestión avanzada

### BE-1126 — Ventas y costo laboral sobre ventas

**Tramo:** C3 · **P1** · **3 d** · _Depende de BE-1113_

Tabla `sales_entries`, carga manual y por CSV, y KPI: costo laboral / ventas, ventas por hora trabajada, costo por franja.

**Criterios**

- Los datos de ventas respetan RLS y permisos de costos.
- Los KPI indican el período y las fuentes.
- Importación con informe de errores.

### BE-1127 — Dotación objetivo y cobertura

**Tramo:** C3 · **P1** · **3 d** · _Depende de BE-1118_

Tabla `staffing_targets` (franja, día, mínimo e ideal) y cálculo de faltantes y excedentes con su costo.

**Criterios**

- Se calcula por franja y sucursal.
- El calendario puede mostrar faltantes y excedentes.
- Los faltantes no bloquean la publicación.

### BE-1128 — Indicadores de rotación

**Tramo:** C3 · **P2** · **1.5 d** · _Depende de BE-202_

Altas, bajas y rotación por período, sector y sucursal.

**Criterios**

- Usa las fechas de activación y desactivación.
- No expone datos individuales a quien no tenga permiso.

---

# ÉPICA BE-10xx — Posterior (referencia, no estimar todavía)

| ID      | Tema                                                            | Nota                                                                          |
| ------- | --------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| BE-1001 | Modo kiosco (PIN personal, cuenta de dispositivo)               | El enum `attendance_source` ya incluye `kiosk`                                |
| BE-1002 | Acceso de profesionales externos (`professional_access_grants`) | Permisos por módulo, alcance y vencimiento                                    |
| BE-1003 | ~~Preliquidación estimativa~~                                   | **Reemplazada por el módulo Costos (BE-11xx)**. Ver `10_MODULO_COSTOS.md`     |
| BE-1004 | Adelantos                                                       | Se integra con Costos como descuento configurable; sin descuentos automáticos |
| BE-1005 | Encuestas de clima                                              | Umbral mínimo de anonimato                                                    |
| BE-1006 | Alertas informativas configurables                              | Describir el hecho, no calificarlo                                            |
| BE-1007 | Cobro automático (Mercado Pago, webhooks idempotentes)          | Después de definir precio                                                     |
| BE-1008 | Acceso excepcional de soporte registrado                        | Temporal, con motivo                                                          |
| BE-1009 | Integraciones contables                                         | Según demanda                                                                 |
| BE-1010 | Sincronización offline                                          | Solo si se valida la necesidad                                                |

---

# Anexo A — Orden de migraciones

| N.º  | Archivo                           | Contenido                                               |
| ---- | --------------------------------- | ------------------------------------------------------- |
| 0001 | `extensions_enums`                | Extensiones, enums, utilidades                          |
| 0002 | `profiles_businesses_memberships` | Perfiles, negocios, membresías, alcance de encargados   |
| 0003 | `permissions_helpers`             | `role_permissions`, funciones de RLS                    |
| 0004 | `structure`                       | Sucursales, sectores, puestos                           |
| 0005 | `employees_invitations`           | Empleados e invitaciones                                |
| 0006 | `audit`                           | `audit_logs` y triggers                                 |
| 0007 | `shifts`                          | Turnos, exclusión, triggers                             |
| 0008 | `publications`                    | Publicaciones y "visto"                                 |
| 0009 | `attendance`                      | Eventos, overrides, correcciones, aprobaciones, vistas  |
| 0010 | `notifications`                   | Notificaciones y preferencias                           |
| 0011 | `plans_terms`                     | Planes, entitlements, términos                          |
| 0012 | `rpc_core`                        | `create_business`, marcación, publicación, correcciones |
| 0013 | `requests_timeoff`                | Solicitudes y bloques (Tramo B)                         |
| 0014 | `reports_periods`                 | Reportes y cierre (Tramo B)                             |
| 0015 | `jobs`                            | Programación de trabajos (Tramo B)                      |
| 0016 | `cost_enums`                      | Tipos del módulo Costos (C1)                            |
| 0017 | `cost_settings`                   | Ajustes de costos por negocio (C1)                      |
| 0018 | `compensation`                    | Esquemas de pago con vigencias (C1)                     |
| 0019 | `pay_rules`                       | Reglas de pago (C1)                                     |
| 0020 | `pay_items`                       | Adicionales, beneficios, descuentos y ajustes (C1)      |
| 0021 | `absences_policy`                 | Ampliación de bloques y política de ausencias (C1)      |
| 0022 | `leave`                           | Vacaciones: tabla por antigüedad y ajustes (C1)         |
| 0023 | `budgets_runs`                    | Presupuestos, corridas y líneas de costo (C1/C2)        |
| 0024 | `cost_c3`                         | Ventas y dotación objetivo (C3)                         |
| 0025 | `rule_templates`                  | Plantillas de reglas (C2)                               |

# Anexo B — Edge Functions

| Función                    | Propósito                         | Disparo                                 |
| -------------------------- | --------------------------------- | --------------------------------------- |
| `send-invitation`          | Envía invitación por email        | Llamada desde RPC/cliente autenticado   |
| `send-notification-emails` | Envía notificaciones pendientes   | Programada (2–5 min)                    |
| `flag-missing-out`         | Detecta jornadas sin salida       | Programada (15 min)                     |
| `expire-invitations`       | Vence invitaciones                | Diaria                                  |
| `export-csv`               | Genera CSV seguro                 | Llamada autenticada                     |
| `compute-costs`            | Cálculo oficial de costos (motor) | Llamada autenticada (`costs.read_all`)  |
| `my-estimate`              | Estimación del propio empleado    | Llamada autenticada (`self.estimate`)   |
| `export-costs-csv`         | CSV de costos auditado            | Llamada autenticada (`costs.export`)    |
| `project-schedule-cost`    | Proyección del horario            | Llamada autenticada (o en el navegador) |

**Reglas para Edge Functions:** validar el JWT, no confiar en el `business_id` del cuerpo sin verificar permiso, no loguear datos personales, usar secretos del entorno, responder con códigos de error estables.

# Anexo C — Casos de prueba de base de datos (pgTAP)

| ID   | Caso                                                                               |
| ---- | ---------------------------------------------------------------------------------- |
| T-01 | Usuario de A no lee ninguna fila de B (todas las tablas)                           |
| T-02 | Usuario sin membresía no lee nada                                                  |
| T-03 | Membresía inactiva = sin acceso                                                    |
| T-04 | Encargado no escribe fuera de su alcance                                           |
| T-05 | Empleado solo ve su ficha, sus marcaciones y turnos publicados                     |
| T-06 | `attendance_events` rechaza `UPDATE`/`DELETE`                                      |
| T-07 | `audit_logs` rechaza `UPDATE`/`DELETE`                                             |
| T-08 | `clock_in` idempotente por `client_event_id`                                       |
| T-09 | `clock_in` con jornada abierta → `ALREADY_OPEN`                                    |
| T-10 | `clock_out` sin entrada → `NO_OPEN_SESSION`                                        |
| T-11 | Turnos superpuestos → `OVERLAP`; turno cortado permitido                           |
| T-12 | Turno nocturno: duración y fecha correctas                                         |
| T-13 | Corrección aprobada conserva original y crea override                              |
| T-14 | Corrección decidida dos veces → `INVALID_STATE`                                    |
| T-15 | Publicar dos veces crea versión 2 y marca modificados                              |
| T-16 | Último admin no se puede quitar                                                    |
| T-17 | Invitación vencida/usada → `INVITE_INVALID`                                        |
| T-18 | Toda tabla en `public` tiene RLS activada                                          |
| T-19 | Período cerrado bloquea marcación, corrección y edición                            |
| T-20 | CSV escapa celdas con `=`, `+`, `-`, `@`                                           |
| T-21 | Límite de empleados del plan → `LIMIT_REACHED`                                     |
| T-22 | Un empleado no ve email/teléfono de compañeros                                     |
| T-23 | Un empleado no lee `compensation_plans`, `pay_rules` ni `cost_lines`               |
| T-24 | Encargado con visibilidad `none` no obtiene montos por tabla, RPC ni Edge Function |
| T-25 | Usuario del negocio A no obtiene costos del negocio B                              |
| T-26 | `my-estimate` ignora un `employee_id` del cuerpo y respeta el nivel de visibilidad |
| T-27 | Vigencias de tarifa superpuestas → `RATE_OVERLAP`                                  |
| T-28 | Corrida congelada no se puede modificar                                            |
| T-29 | Exportación de costos escapa fórmulas y queda auditada                             |
| T-30 | Cambios de tarifa, reglas, políticas y visibilidad quedan en auditoría             |
