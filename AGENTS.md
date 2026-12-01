# Reglas Innegociables de Ingeniería, Arquitectura y Producto — NEXO

Este archivo rige todo el desarrollo del monorepo **NEXO**. Ningún cambio, historia ni Pull Request puede violar estas reglas.

---

## 0. Estructura del Monorepo y Alcance Activo

- `apps/web/` → Frontend SPA (React 19 + TypeScript estricto + Vite + Tailwind CSS v3.4 + React Router v7).
- `supabase/` → Backend declarativo (migraciones PostgreSQL, RLS, RPC, Edge Functions Deno, `seed.sql` y tests `pgTAP`).
- `packages/` → Reservado para paquetes puros compartidos (`packages/cost-engine` recién en Tramo C1; **no crear antes**).
- `docs/` → Fuente de verdad funcional (`docs/md/`), manual y activos de marca (`docs/branding/`), generadores (`docs/build/`), compilados (`docs/pdf/`) y registro de decisiones (`docs/adr/`).

**Frontera de alcance activa: Tramo A (MVP demostrable).**
No implementar tablas, pantallas ni lógica de **Tramo B** (solicitudes, reportes/cierre de período, PWA) ni del **Módulo Costos (Tramos C1–C3)** hasta cerrar y validar el Tramo A.

---

## 1. Seguridad y Multi-tenancy (PostgreSQL / Supabase)

- [ ] Toda tabla de negocio incluye `business_id uuid not null references businesses(id)` y claves foráneas compuestas `(business_id, id)` en relaciones intra-tenant sensibles.
- [ ] Toda tabla en `public` nace con `ALTER TABLE ... ENABLE ROW LEVEL SECURITY` y **sin policies por defecto** (_deny-by-default_). Ninguna tabla entra sin su test de aislamiento en `supabase/tests/` (`BE-106`).
- [ ] **Prohibido** exponer, importar o referenciar `SUPABASE_SERVICE_ROLE_KEY` en `apps/web` o en variables `VITE_*`. Solo puede existir en secretos de servidor, Edge Functions o CI.
- [ ] No existe «negocio activo» implícito en el servidor: toda función RPC recibe `p_business_id` y valida explícitamente membresía (`is_member`), permiso (`has_perm`) y alcance (`in_my_scope`) dentro de la función usando `(select auth.uid())`.
- [ ] Toda función `SECURITY DEFINER` fija `SET search_path = public`, revoca `EXECUTE` a `public` y `anon`, y otorga `EXECUTE` únicamente a `authenticated`.
- [ ] Toda Edge Function valida el JWT entrante, verifica permisos contra la base, nunca confía en `business_id` ni `employee_id` del body sin validar, y **jamás registra PII, tokens, hashes ni importes en logs**.
- [ ] Toda exportación CSV escapa celdas que comiencen con `=`, `+`, `-` o `@` contra inyección de fórmulas.

---

## 2. Integridad de Dominio y Datos

- [ ] **Hora oficial del servidor:** la hora de marcación la fija exclusivamente PostgreSQL con `now()` dentro de la RPC; el cliente jamás fija `occurred_at`.
- [ ] **Idempotencia:** toda marcación exige `client_event_id` (UUID generado en el cliente antes del envío y reutilizado en reintentos) con restricción `UNIQUE (business_id, client_event_id)`.
- [ ] **Inmutabilidad (_append-only_):** `attendance_events` y `audit_logs` tienen `REVOKE UPDATE, DELETE` y trigger `forbid_mutation()`. Las correcciones conservan intacto el registro original usando `attendance_overrides` + nuevo evento (`source = 'correction'`).
- [ ] **Sin borrado físico:** entidades con historial (`businesses`, `branches`, `departments`, `positions`, `employees`, `shifts`, `shift_publications`) usan desactivación lógica o estado `cancelled`; nunca `DELETE`.
- [ ] **No superposición y zonas horarias:** `shifts` almacena fecha/hora local, deriva `starts_at` / `ends_at` (`timestamptz`) por trigger con la zona IANA del negocio (soportando cruce de medianoche) y bloquea solapamientos en base mediante `EXCLUDE USING gist (employee_id WITH =, tstzrange(starts_at, ends_at, '[)') WITH &&) WHERE (status <> 'cancelled')`.
- [ ] **Códigos de error estables:** las RPC devuelven códigos canónicos (`NOT_MEMBER`, `FORBIDDEN`, `NOT_EMPLOYEE`, `ALREADY_OPEN`, `NO_OPEN_SESSION`, `OVERLAP`, `PERIOD_CLOSED`, `INVALID_STATE`, `LIMIT_REACHED`, `FEATURE_DISABLED`, `INVITE_INVALID`) traducidos en el cliente.
- [ ] **Migraciones y datos ficticios:** nunca se edita una migración ya creada/aplicada; cada cambio de esquema regenera `apps/web/src/shared/types/database.ts` sin `diff` en CI. Prohibido usar datos reales en local, `seed.sql`, tests o capturas.

---

## 3. Arquitectura Frontend, UX, Accesibilidad y Marca

- [ ] **Feature-slice estricto:** el código de dominio vive en `src/features/<feature>/` (`api/`, `components/`, `hooks/`, `pages/`, `schemas/`, `types.ts`, `index.ts`). Una feature nunca importa rutas internas de otra feature (solo su `index.ts`).
- [ ] **Acceso a datos encapsulado:** ningún componente ni página importa `supabase` directamente; todo pasa por hooks de TanStack Query en `features/*/api` con claves `[feature, businessId, ...params]`.
- [ ] **Sin actualización optimista en acciones críticas:** marcar entrada/salida, publicar cronograma, aprobar/rechazar correcciones o solicitudes y cerrar período esperan confirmación real del servidor antes de mostrar éxito. En falla de red al marcar, mostrar explícitamente `"No se registró"` y permitir reintentar con el mismo `client_event_id`.
- [ ] **Fechas centralizadas:** prohibido usar `new Date().toLocale*` suelto; toda operación y formateo pasa por `src/shared/lib/datetime.ts` respetando la zona horaria del negocio, formato 24 h (`09:02`) y `font-variant-numeric: tabular-nums`.
- [ ] **Marca y accesibilidad WCAG 2.1 AA:** diseñar **mobile-first a 360 px**, usar exclusivamente tokens de `tokens.css` / `tailwind.preset.ts`, prohibido texto Menta (`#12C28D`) sobre fondos claros (usar `#087A58`), inputs con texto ≥ `16px`, áreas táctiles ≥ `44×44 px`, `<html lang="es-AR">`, foco de teclado visible, `prefers-reduced-motion` y estados `cargando / vacío / error / éxito` completos.
- [ ] **Estados triplemente codificados:** todo badge o indicador de estado lleva siempre **ícono + palabra + color** (nunca solo color).
- [ ] **Copy y límites legales:** todos los textos de interfaz viven centralizados en `src/shared/i18n/es-AR.ts` en español rioplatense con voseo (`Publicá`, `Marcá`, `Sumá`), respetando el glosario oficial (`01_BRANDING.md`) y sin prometer jamás cumplimiento laboral automático ni liquidación de sueldos.

---

## 4. Flujo Operativo de Desarrollo

1. **Avance por sub-paso:** ejecutar un único sub-paso del plan a la vez, explicar cómo verificarlo y esperar confirmación antes de avanzar al siguiente.
2. **Guía de Docker paso a paso:** siempre que un comando requiera contenedores (`supabase start`, `supabase db reset`, `supabase test db`), indicar explícitamente qué abrir en Docker Desktop, qué estado verificar y qué comando correr.
