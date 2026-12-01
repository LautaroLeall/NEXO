# NEXO — Documentación técnica

**Versión 2.2 · 28 de noviembre de 2026**

**Para:** desarrollo (frontend, backend, base de datos, QA).

**Dueño del documento:** desarrollador.

> Este documento es la **fuente de verdad técnica**. Las reglas de negocio están en `02_DOCUMENTACION_FUNCIONAL.md`; el trabajo a hacer, en los backlogs (`07`, `08`, `09`). Todo lo que se marca **[VERIFICAR]** depende de la versión vigente de una herramienta o de un servicio y debe comprobarse al implementar.

---

## 1. Registro de decisiones técnicas (ADR)

| ID      | Decisión                                                                                                                                | Motivo                                                            | Estado    |
| ------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | --------- |
| ADR-001 | **Monolito modular sobre Supabase** (Postgres + Auth + Edge Functions + Storage). Sin microservicios                                    | Un solo desarrollador; menos piezas que mantener                  | Aprobada  |
| ADR-002 | **Base compartida con `business_id` en cada tabla** + RLS estricta                                                                      | Multi-tenant simple y seguro                                      | Aprobada  |
| ADR-003 | **Roles fijos** (`admin`, `manager`, `employee`) con tabla de permisos sembrada                                                         | Evitar RBAC dinámico en el MVP                                    | Aprobada  |
| ADR-004 | **La hora de marcación la fija la base** (`now()`) dentro de una función RPC; el cliente no envía `occurred_at`                         | Integridad de asistencia                                          | Aprobada  |
| ADR-005 | **Eventos de asistencia inmutables**; correcciones por tabla aparte y "overrides"                                                       | Trazabilidad                                                      | Aprobada  |
| ADR-006 | **Auditoría por triggers**, tabla de solo agregado                                                                                      | No depender del cliente                                           | Aprobada  |
| ADR-007 | **Turnos:** fecha local + hora local + `starts_at/ends_at` (timestamptz) derivados con la zona del negocio                              | Resuelve cruce de medianoche y consultas                          | Aprobada  |
| ADR-008 | **Superposición de turnos bloqueada en base** con restricción de exclusión                                                              | Garantía real, no solo UI                                         | Aprobada  |
| ADR-009 | **Frontend:** React + TypeScript + Vite + Tailwind + TanStack Query. Estado de UI mínimo con Zustand                                    | Stack conocido                                                    | Aprobada  |
| ADR-010 | **Notificaciones:** in-app (tabla + Realtime) y email con Resend. Push y WhatsApp quedan fuera del MVP                                  | Costo/complejidad                                                 | Aprobada  |
| ADR-011 | **PWA después del Tramo B.** Sin offline para marcaciones                                                                               | Complejidad de sincronización                                     | Aprobada  |
| ADR-012 | **Idempotencia de marcación** con `client_event_id` único                                                                               | Evitar duplicados por doble toque/reintento                       | Aprobada  |
| ADR-013 | **Habilitación de funciones por plan** con tabla `business_entitlements`                                                                | No mostrar lo que no está contratado                              | Aprobada  |
| ADR-014 | **Tests de aislamiento entre negocios automatizados en CI**                                                                             | Riesgo #1 del producto                                            | Aprobada  |
| ADR-015 | **Motor de costos como paquete TypeScript puro** (`packages/cost-engine`), sin acceso a base, compartido por Edge Functions y navegador | Mismos números en servidor y cliente; testeable con casos dorados | Propuesta |
| ADR-016 | **Cálculo oficial de costos en Edge Function** con el JWT del usuario (RLS aplicada); snapshots en `cost_runs`/`cost_lines`             | Seguridad y reproducibilidad                                      | Propuesta |
| ADR-017 | **Tablas de remuneración con permisos propios** (`compensation.*`, `costs.*`); el empleado solo accede por `my-estimate`                | Datos sensibles                                                   | Propuesta |
| ADR-018 | **Sin valores legales en el código**: reglas, divisores y porcentajes son datos configurables, con plantillas versionadas y revisadas   | Las normas cambian; el producto es neutro                         | Propuesta |

Registrar cada decisión nueva con el formato `ADR-0XX` en `/docs/adr/`.

---

## 2. Arquitectura

```mermaid
flowchart TD
    subgraph Cliente
      WEB[React SPA responsive]
    end
    subgraph Vercel
      HOST[Hosting estático + headers de seguridad]
    end
    subgraph Supabase
      AUTH[Auth]
      PG[(PostgreSQL + RLS)]
      RPC[Funciones SQL / RPC]
      EDGE[Edge Functions Deno]
      RT[Realtime]
      CRON[pg_cron / Scheduled Functions]
      ST[Storage]
    end
    MAIL[Resend - email]
    WEB --> HOST
    WEB -->|supabase-js + JWT| AUTH
    WEB -->|RLS + RPC| PG
    WEB --> RPC
    WEB --> RT
    EDGE --> MAIL
    CRON --> EDGE
    CRON --> PG
    PG --> RT
```

### Principios

1. **La base de datos es la autoridad.** Reglas críticas (tenant, permisos, hora oficial, no superposición, inmutabilidad) viven en Postgres, no en el navegador.
2. **El cliente nunca recibe `service_role`.** Solo clave pública (`anon`/publishable). Las operaciones privilegiadas van en funciones SQL `SECURITY DEFINER` o Edge Functions.
3. **Cada tabla de negocio tiene `business_id`** y RLS activa.
4. **Operaciones críticas por RPC** (marcar, publicar, decidir solicitudes, cerrar período) para que sean atómicas y auditables.
5. **Lectura por RLS directa** (con `select` de supabase-js) para listados simples.

### Entornos

| Entorno    | Frontend              | Supabase                        | Datos              |
| ---------- | --------------------- | ------------------------------- | ------------------ |
| Local      | `vite dev`            | Supabase CLI (`supabase start`) | Semillas ficticias |
| Staging    | Vercel preview/branch | Proyecto Supabase staging       | Ficticios          |
| Producción | Vercel producción     | Proyecto Supabase producción    | Reales             |

Nunca cargar datos reales en local ni staging.

---

## 3. Stack

| Capa            | Tecnología                                                         | Notas                                      |
| --------------- | ------------------------------------------------------------------ | ------------------------------------------ |
| Lenguaje        | TypeScript (estricto)                                              | `strict: true`, `noUncheckedIndexedAccess` |
| UI              | React 19 + Vite                                                    |                                            |
| Estilos         | Tailwind CSS                                                       | Tokens en `01_BRANDING.md`                 |
| Ruteo           | React Router [VERIFICAR versión]                                   | Rutas por feature                          |
| Datos remotos   | TanStack Query                                                     | Caché, reintentos, invalidación            |
| Estado UI       | Zustand                                                            | Solo UI (negocio activo, filtros, modales) |
| Formularios     | React Hook Form + Zod                                              | Esquemas compartidos                       |
| Fechas          | `date-fns` + `date-fns-tz`                                         | Zona del negocio                           |
| Íconos          | `lucide-react`                                                     |                                            |
| Backend         | Supabase (Postgres, Auth, RLS, RPC, Edge Functions Deno, Realtime) |                                            |
| Email           | Resend                                                             | Dominio con SPF/DKIM/DMARC                 |
| Hosting         | Vercel                                                             |                                            |
| Tests unitarios | Vitest + Testing Library                                           |                                            |
| Tests E2E       | Cypress                                                            | Ya lo dominás                              |
| Tests de base   | pgTAP (CI con Supabase CLI) y/o PGlite para pruebas rápidas        | Aislamiento y RLS                          |
| CI              | GitHub Actions                                                     |                                            |
| Errores         | Sentry u otra herramienta equivalente [VERIFICAR plan gratuito]    |                                            |
| PWA (después)   | `vite-plugin-pwa`                                                  |                                            |

### Generación de tipos

`supabase gen types typescript` → `src/shared/types/database.ts`. Se regenera tras cada migración y se verifica en CI.

---

## 4. Estructura del repositorio

Un solo repositorio (monorepo simple):

```text
nexo/
├─ apps/
│  └─ web/                      # Frontend React
│     ├─ src/
│     │  ├─ app/                # Router, providers, layouts
│     │  ├─ features/           # Feature-slice (ver abajo)
│     │  ├─ shared/             # ui/, hooks/, lib/, types/, config/
│     │  └─ main.tsx
│     ├─ cypress/
│     └─ vite.config.ts
├─ supabase/
│  ├─ migrations/               # SQL versionado (orden numérico)
│  ├─ functions/                # Edge Functions (Deno)
│  ├─ tests/                    # pgTAP / tests de RLS
│  ├─ seed.sql                  # Datos ficticios
│  └─ config.toml
├─ docs/
│  ├─ adr/
│  └─ *.md
├─ .github/workflows/
└─ package.json
```

### Feature-slice (frontend)

```text
features/
├─ auth/            # login, registro, invitación, recuperar contraseña
├─ business/        # alta de negocio, configuración, sucursales, sectores, puestos
├─ team/            # empleados
├─ schedule/        # calendario, turnos, publicación
├─ attendance/      # marcación, jornadas, correcciones, aprobación
├─ requests/        # solicitudes y novedades
├─ reports/         # horas, exportación, cierre de período
├─ notifications/
├─ audit/
└─ billing/         # plan y entitlements (mínimo)
```

Cada feature contiene: `api/` (consultas y mutaciones), `components/`, `hooks/`, `pages/`, `schemas/` (Zod), `types.ts`, `index.ts` (API pública).

**Regla:** una feature no importa de otra salvo por su `index.ts`.

---

## 5. Modelo de datos

### 5.1 Convenciones

- Claves primarias `uuid` con `gen_random_uuid()`.
- Todas las tablas de negocio: `business_id uuid not null references businesses(id)`.
- `created_at timestamptz default now()`, `updated_at` con trigger donde aplique.
- Nombres en inglés, `snake_case`. Textos de interfaz en español.
- Enums como tipos Postgres.
- Borrado lógico (`status`/`deactivated_at`) para todo lo que tenga historial; **no hay `DELETE`** sobre asistencia, auditoría ni publicaciones.
- Integridad entre tenants con **claves foráneas compuestas** `(business_id, id)` donde es crítico.

### 5.2 Diagrama

```mermaid
erDiagram
    BUSINESSES ||--o{ MEMBERSHIPS : has
    PROFILES ||--o{ MEMBERSHIPS : joins
    BUSINESSES ||--o{ BRANCHES : has
    BUSINESSES ||--o{ DEPARTMENTS : has
    BUSINESSES ||--o{ POSITIONS : has
    BUSINESSES ||--o{ EMPLOYEES : owns
    PROFILES |o--o{ EMPLOYEES : links
    EMPLOYEES ||--o{ SHIFTS : scheduled
    SHIFT_PUBLICATIONS ||--o{ SHIFTS : includes
    EMPLOYEES ||--o{ ATTENDANCE_EVENTS : records
    ATTENDANCE_EVENTS ||--o{ ATTENDANCE_OVERRIDES : overridden_by
    EMPLOYEES ||--o{ ATTENDANCE_CORRECTIONS : requests
    EMPLOYEES ||--o{ REQUESTS : creates
    REQUESTS ||--o{ TIME_OFF_BLOCKS : generates
    BUSINESSES ||--o{ PERIOD_CLOSURES : closes
    BUSINESSES ||--o{ NOTIFICATIONS : sends
    BUSINESSES ||--o{ AUDIT_LOGS : records
```

### 5.3 Tablas principales

| Tabla                                    | Propósito                                     | Campos clave                                                                                                                                          |
| ---------------------------------------- | --------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `profiles`                               | Identidad (1:1 con `auth.users`)              | `id`, `full_name`, `phone`                                                                                                                            |
| `businesses`                             | Tenant                                        | `id`, `name`, `legal_name`, `timezone`, `status`, `plan_id`                                                                                           |
| `memberships`                            | Usuario ↔ negocio + rol                       | `business_id`, `user_id`, `role`, `status`                                                                                                            |
| `manager_scopes`                         | Sectores/sucursales que gestiona un encargado | `membership_id`, `branch_id`, `department_id`                                                                                                         |
| `role_permissions`                       | Matriz rol → permiso (sembrada)               | `role`, `permission`                                                                                                                                  |
| `branches` / `departments` / `positions` | Estructura del negocio                        | `business_id`, `name`, `active`                                                                                                                       |
| `employees`                              | Ficha de persona                              | `business_id`, `user_id?`, `code`, `first_name`, `last_name`, `email?`, `phone?`, `position_id`, `department_id`, `branch_id`, `hire_date?`, `status` |
| `employee_branches`                      | Una persona en varias sucursales              | `employee_id`, `branch_id`                                                                                                                            |
| `invitations`                            | Invitaciones                                  | `business_id`, `employee_id`, `email`, `role`, `token_hash`, `status`, `expires_at`                                                                   |
| `shifts`                                 | Turnos                                        | ver 5.4                                                                                                                                               |
| `shift_publications`                     | Versiones publicadas                          | `period_start`, `period_end`, `version`, `snapshot jsonb`, `published_by`                                                                             |
| `shift_acknowledgements`                 | "Visto" del empleado                          | `publication_id`, `employee_id`, `seen_at`                                                                                                            |
| `attendance_events`                      | Marcaciones (inmutables)                      | ver 5.5                                                                                                                                               |
| `attendance_overrides`                   | Marca evento como reemplazado/anulado         | `event_id`, `kind`, `correction_id`                                                                                                                   |
| `attendance_corrections`                 | Pedidos de corrección                         | ver 5.5                                                                                                                                               |
| `attendance_approvals`                   | Aprobación de jornadas                        | `business_id`, `in_event_id`, `approved_by`, `approved_at`                                                                                            |
| `requests`                               | Solicitudes                                   | ver 5.6                                                                                                                                               |
| `time_off_blocks`                        | Francos, ausencias, vacaciones                | `employee_id`, `start_date`, `end_date`, `kind`, `request_id`                                                                                         |
| `holidays`                               | Feriados informativos                         | `date`, `name`, `business_id?`                                                                                                                        |
| `period_closures`                        | Cierres                                       | `period_start`, `period_end`, `status`, `closed_by`, `report_snapshot`                                                                                |
| `notifications`                          | Avisos                                        | `user_id`, `type`, `title`, `body`, `data`, `read_at`, `email_status`                                                                                 |
| `notification_preferences`               | Preferencias                                  | `user_id`, `business_id`, `type`, `in_app`, `email`                                                                                                   |
| `audit_logs`                             | Auditoría (solo agregado)                     | `business_id`, `actor_id`, `action`, `entity`, `entity_id`, `old`, `new`, `reason`, `at`                                                              |
| `plans` / `business_entitlements`        | Planes y funciones habilitadas                | `plan_id`, `feature_key`, `enabled`, `limit_value`                                                                                                    |
| `terms_acceptances`                      | Aceptación de términos y privacidad           | `user_id`, `document`, `version`, `accepted_at`                                                                                                       |

**Módulo Costos (Tramos C1–C3):** `cost_settings`, `compensation_plans`, `pay_rules`, `pay_items`, `employee_pay_items`, `manual_adjustments`, `absence_policies`, `leave_entitlement_tiers`, `leave_adjustments`, `cost_budgets`, `cost_runs`, `cost_lines`, `rule_templates`, `sales_entries`, `staffing_targets`; ampliación de `time_off_blocks` y `holidays`. **DDL completo en `10_MODULO_COSTOS.md`, sección 11.** No crear antes de su tramo.

**Etapa 2 (no crear aún):** `advances` (se integran a Costos como descuentos), `surveys*`, `alerts`, `professional_access_grants`, `hr_service_*`, `subscriptions`.

### 5.4 SQL base (extracto ejecutable)

```sql
-- 0001_extensions_enums.sql
create extension if not exists pgcrypto;
create extension if not exists btree_gist;

create type app_role as enum ('admin','manager','employee');
create type membership_status as enum ('active','inactive');
create type shift_status as enum ('draft','published','cancelled');
create type attendance_event_type as enum ('in','out');
create type attendance_source as enum ('employee','manager','import','correction','kiosk');
create type correction_type as enum ('add_missing','edit_time','void');
create type decision_status as enum ('pending','approved','rejected','cancelled');
create type request_type as enum ('shift_swap','absence','day_off','vacation','missed_punch','other');
create type time_off_kind as enum ('day_off','absence','vacation');
create type period_status as enum ('open','in_review','closed');

-- 0002_core.sql
create table businesses (
  id uuid primary key default gen_random_uuid(),
  name text not null check (char_length(name) between 2 and 120),
  legal_name text,
  timezone text not null default 'America/Argentina/Buenos_Aires',
  status text not null default 'active' check (status in ('active','suspended','cancelled')),
  plan_id text not null default 'pilot',
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now()
);

create table profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  full_name text,
  phone text,
  created_at timestamptz not null default now()
);

create table memberships (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  user_id uuid not null references auth.users(id),
  role app_role not null,
  status membership_status not null default 'active',
  created_at timestamptz not null default now(),
  unique (business_id, user_id)
);
create index memberships_user_idx on memberships (user_id, business_id) where status = 'active';

create table employees (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  user_id uuid references auth.users(id),
  code text,
  first_name text not null,
  last_name text not null,
  email text,
  phone text,
  position_id uuid,
  department_id uuid,
  branch_id uuid,
  hire_date date,
  status text not null default 'active' check (status in ('active','inactive')),
  created_at timestamptz not null default now(),
  unique (business_id, id),
  unique (business_id, user_id)
);

-- 0003_shifts.sql
create table shifts (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  branch_id uuid,
  department_id uuid,
  local_date date not null,              -- fecha local de inicio
  start_local time not null,
  end_local time not null,
  break_minutes int not null default 0 check (break_minutes between 0 and 240),
  starts_at timestamptz not null,        -- derivado por trigger con la zona del negocio
  ends_at timestamptz not null,
  status shift_status not null default 'draft',
  publication_id uuid,
  note text,
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  foreign key (business_id, employee_id) references employees (business_id, id),
  check (ends_at > starts_at),
  -- un empleado no puede estar en dos turnos a la vez
  exclude using gist (
    employee_id with =,
    tstzrange(starts_at, ends_at, '[)') with &&
  ) where (status <> 'cancelled')
);
create index shifts_lookup_idx on shifts (business_id, employee_id, starts_at);
create index shifts_day_idx on shifts (business_id, local_date);

-- Trigger: calcula starts_at / ends_at con la zona del negocio y soporta cruce de medianoche
create or replace function shifts_compute_times() returns trigger
language plpgsql as $$
declare tz text;
begin
  select timezone into tz from businesses where id = new.business_id;
  new.starts_at := (new.local_date + new.start_local) at time zone tz;
  if new.end_local <= new.start_local then
    new.ends_at := ((new.local_date + 1) + new.end_local) at time zone tz;   -- cruza medianoche
  else
    new.ends_at := (new.local_date + new.end_local) at time zone tz;
  end if;
  new.updated_at := now();
  return new;
end $$;
create trigger shifts_times_bi before insert or update on shifts
for each row execute function shifts_compute_times();

-- 0004_attendance.sql
create table attendance_events (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  event_type attendance_event_type not null,
  occurred_at timestamptz not null default now(),    -- hora oficial: del servidor
  client_event_id uuid not null,                     -- idempotencia
  client_reported_at timestamptz,                    -- solo diagnóstico
  source attendance_source not null,
  shift_id uuid references shifts(id),
  created_by uuid references auth.users(id),
  reason text,                                       -- obligatorio si source <> 'employee'
  created_at timestamptz not null default now(),
  foreign key (business_id, employee_id) references employees (business_id, id),
  unique (business_id, client_event_id),
  check (source = 'employee' or reason is not null)
);
create index att_events_idx on attendance_events (business_id, employee_id, occurred_at);

-- Inmutabilidad: nadie puede UPDATE/DELETE (ni siquiera vía RLS)
revoke update, delete on attendance_events from anon, authenticated;
create or replace function forbid_mutation() returns trigger language plpgsql as $$
begin raise exception 'Tabla de solo agregado: % no permite % ', tg_table_name, tg_op; end $$;
create trigger att_events_immutable before update or delete on attendance_events
for each row execute function forbid_mutation();
```

### 5.5 Asistencia: eventos, jornadas y correcciones

**Eventos** (`attendance_events`) son la verdad original, inmutables.

**Overrides** (`attendance_overrides`) marcan qué eventos fueron reemplazados o anulados por una corrección aprobada:

```sql
create table attendance_overrides (
  event_id uuid primary key references attendance_events(id),
  business_id uuid not null,
  kind text not null check (kind in ('superseded','voided')),
  correction_id uuid not null,
  created_at timestamptz not null default now()
);

create table attendance_corrections (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  type correction_type not null,
  target_event_id uuid references attendance_events(id),   -- null si add_missing
  proposed_event_type attendance_event_type,
  proposed_occurred_at timestamptz,
  reason text not null,
  status decision_status not null default 'pending',
  requested_by uuid not null references auth.users(id),
  decided_by uuid references auth.users(id),
  decided_at timestamptz,
  decision_reason text,
  resulting_event_id uuid references attendance_events(id),
  created_at timestamptz not null default now(),
  foreign key (business_id, employee_id) references employees (business_id, id),
  check (type = 'add_missing' or target_event_id is not null),
  check (type = 'void' or (proposed_event_type is not null and proposed_occurred_at is not null))
);
```

**Eventos efectivos** (vista): eventos sin override, incluyendo los creados por correcciones aprobadas (`source = 'correction'`).

```sql
create view attendance_effective_events with (security_invoker = true) as
select e.* from attendance_events e
left join attendance_overrides o on o.event_id = e.id
where o.event_id is null;
```

**Jornadas** (vista derivada que empareja `in` → `out` por persona):

```sql
create view work_sessions with (security_invoker = true) as
with ordered as (
  select e.*, lead(event_type) over w as next_type, lead(id) over w as next_id,
         lead(occurred_at) over w as next_at
  from attendance_effective_events e
  window w as (partition by business_id, employee_id order by occurred_at, id)
)
select o.business_id, o.employee_id,
       o.id as in_event_id,
       case when o.next_type = 'out' then o.next_id end as out_event_id,
       o.occurred_at as started_at,
       case when o.next_type = 'out' then o.next_at end as ended_at,
       case
         when o.next_type = 'out' then 'closed'
         when o.occurred_at < now() - interval '16 hours' then 'missing_out'
         else 'open'
       end as session_state
from ordered o
where o.event_type = 'in';
```

Estados de aprobación: una jornada cerrada es **Pendiente** salvo que exista fila en `attendance_approvals(in_event_id)`.
Las salidas sin entrada ("huérfanas") se detectan con una vista aparte (`orphan_out_events`).

### 5.6 Solicitudes y bloques

```sql
create table requests (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  type request_type not null,
  start_date date,
  end_date date,
  category text,                       -- lista cerrada para ausencias
  description text check (char_length(description) <= 500),
  target_shift_id uuid references shifts(id),
  counterpart_employee_id uuid,
  counterpart_accepted boolean,
  status decision_status not null default 'pending',
  decided_by uuid references auth.users(id),
  decided_at timestamptz,
  decision_reason text,
  created_by uuid not null references auth.users(id),
  created_at timestamptz not null default now(),
  foreign key (business_id, employee_id) references employees (business_id, id)
);

create table time_off_blocks (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  kind time_off_kind not null,
  start_date date not null,
  end_date date not null check (end_date >= start_date),
  request_id uuid references requests(id),
  created_by uuid references auth.users(id),
  foreign key (business_id, employee_id) references employees (business_id, id)
);
```

### 5.7 Auditoría

```sql
create table audit_logs (
  id bigint generated always as identity primary key,
  business_id uuid,
  actor_id uuid,
  action text not null,                -- 'INSERT' | 'UPDATE' | 'DELETE' | 'custom:publish' ...
  entity text not null,
  entity_id text,
  old_data jsonb,
  new_data jsonb,
  reason text,
  request_id text,
  at timestamptz not null default now()
);
revoke update, delete on audit_logs from anon, authenticated;
create trigger audit_immutable before update or delete on audit_logs
for each row execute function forbid_mutation();
create index audit_idx on audit_logs (business_id, at desc);
```

Trigger genérico `audit_row_change()` aplicado a: `employees`, `memberships`, `shifts`, `shift_publications`, `attendance_corrections`, `attendance_approvals`, `requests`, `period_closures`, `time_off_blocks`, `businesses`. **No** se guardan tokens, contraseñas ni documentos.

---

## 6. Seguridad y multiempresa

### 6.1 Funciones auxiliares de RLS

```sql
create or replace function is_member(b uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from memberships m
    where m.business_id = b and m.user_id = (select auth.uid()) and m.status = 'active');
$$;

create or replace function my_role(b uuid) returns app_role
language sql stable security definer set search_path = public as $$
  select m.role from memberships m
  where m.business_id = b and m.user_id = (select auth.uid()) and m.status = 'active';
$$;

create or replace function has_perm(b uuid, perm text) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (
    select 1 from memberships m
    join role_permissions rp on rp.role = m.role
    where m.business_id = b and m.user_id = (select auth.uid())
      and m.status = 'active' and rp.permission = perm);
$$;

create or replace function my_employee_id(b uuid) returns uuid
language sql stable security definer set search_path = public as $$
  select e.id from employees e
  where e.business_id = b and e.user_id = (select auth.uid()) and e.status = 'active';
$$;

create or replace function in_my_scope(b uuid, br uuid, dep uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select case my_role(b)
    when 'admin' then true
    when 'manager' then exists (
      select 1 from memberships m join manager_scopes s on s.membership_id = m.id
      where m.business_id = b and m.user_id = (select auth.uid()) and m.status='active'
        and (s.branch_id is null or s.branch_id = br)
        and (s.department_id is null or s.department_id = dep))
    else false end;
$$;
```

### 6.2 Catálogo de permisos (`role_permissions`)

| Permiso                                          | admin |       manager       |      employee       |
| ------------------------------------------------ | :---: | :-----------------: | :-----------------: |
| `business.manage`                                |   ✓   |                     |                     |
| `billing.manage`                                 |   ✓   |                     |                     |
| `employees.read_all`                             |   ✓   |                     |                     |
| `employees.read_scope`                           |   ✓   |          ✓          |                     |
| `employees.write`                                |   ✓   | ✓ (sin desactivar)  |                     |
| `employees.deactivate`                           |   ✓   |                     |                     |
| `shifts.write`                                   |   ✓   |          ✓          |                     |
| `shifts.publish`                                 |   ✓   |  ✓ (si habilitado)  |                     |
| `attendance.manual_entry`                        |   ✓   |          ✓          |                     |
| `attendance.approve`                             |   ✓   |          ✓          |                     |
| `attendance.read_scope`                          |   ✓   |          ✓          |                     |
| `corrections.decide`                             |   ✓   |          ✓          |                     |
| `requests.decide`                                |   ✓   |          ✓          |                     |
| `reports.read`                                   |   ✓   |          ✓          |                     |
| `reports.export`                                 |   ✓   |          ✓          |                     |
| `periods.close`                                  |   ✓   |                     |                     |
| `audit.read`                                     |   ✓   |          ✓          |                     |
| `self.clock`                                     |   ✓   |          ✓          |          ✓          |
| `self.requests`                                  |   ✓   |          ✓          |          ✓          |
| `compensation.read` / `compensation.write`       |   ✓   |                     |                     |
| `costs.read_all`                                 |   ✓   |                     |                     |
| `costs.read_totals` / `costs.read_scope_persons` |   ✓   | según configuración |                     |
| `costs.export`                                   |   ✓   |                     |                     |
| `pay_rules.write`                                |   ✓   |                     |                     |
| `absences.classify`                              |   ✓   |   ✓ (su alcance)    |                     |
| `self.estimate`                                  |   ✓   |          ✓          | según configuración |

### 6.3 Políticas RLS (ejemplos tipo)

```sql
alter table employees enable row level security;

-- Lectura: admin ve todo; manager ve su alcance; empleado ve su ficha y compañeros del equipo publicado
create policy employees_select on employees for select using (
  has_perm(business_id,'employees.read_all')
  or in_my_scope(business_id, branch_id, department_id)
  or id = my_employee_id(business_id)
);
create policy employees_insert on employees for insert with check (
  has_perm(business_id,'employees.write') and in_my_scope(business_id, branch_id, department_id)
);
create policy employees_update on employees for update
  using (has_perm(business_id,'employees.write') and in_my_scope(business_id, branch_id, department_id))
  with check (has_perm(business_id,'employees.write') and in_my_scope(business_id, branch_id, department_id));
-- sin policy de DELETE: no se borra

alter table shifts enable row level security;
create policy shifts_select on shifts for select using (
  has_perm(business_id,'shifts.write')
  or employee_id = my_employee_id(business_id)
  or (status = 'published' and is_member(business_id))       -- equipo ve lo publicado
);
create policy shifts_write on shifts for all
  using (has_perm(business_id,'shifts.write') and in_my_scope(business_id, branch_id, department_id))
  with check (has_perm(business_id,'shifts.write') and in_my_scope(business_id, branch_id, department_id));

alter table attendance_events enable row level security;
create policy att_select on attendance_events for select using (
  employee_id = my_employee_id(business_id)
  or has_perm(business_id,'attendance.read_scope')           -- se refina por alcance en la vista/RPC
);
-- sin policy de INSERT/UPDATE/DELETE: solo se escribe vía RPC security definer
```

**Regla:** toda tabla nueva nace con `enable row level security` y **sin** policies hasta definirlas explícitamente (deny por defecto). Un test de CI falla si existe una tabla en `public` sin RLS.

### 6.4 Autorización y tenant

- **No existe "negocio activo" en el servidor.** Cada fila lleva su `business_id`; el acceso se decide por membresía. El frontend guarda el negocio seleccionado solo para filtrar.
- Las RPC reciben `p_business_id` y **lo validan** contra `is_member`/`has_perm` dentro de la función. Nunca se confía en que el cliente lo mande bien.
- Funciones `SECURITY DEFINER`: siempre `set search_path = public` y revocar `execute` a `public`, otorgando solo a `authenticated`.

### 6.5 Autenticación

- Email + contraseña (Supabase Auth) y, opcionalmente, Google OAuth.
- **Confirmación de email obligatoria.**
- Política de contraseñas y protección de fuerza bruta de Auth habilitadas [VERIFICAR configuración].
- **MFA recomendado fuertemente para administradores** (TOTP); obligatorio antes de abrir a clientes pagos [decisión pendiente DEC-012].
- Invitaciones: token aleatorio de un solo uso, se guarda **solo el hash**, vence a los 7 días.
- Sesión: JWT corto + refresh gestionado por supabase-js. No guardar datos sensibles en `localStorage` más allá de la sesión del SDK.

### 6.6 Protección del frontend

- Headers en `vercel.json`: `Content-Security-Policy` restrictiva (self + Supabase + fuentes), `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `frame-ancestors 'none'`.
- Sin `dangerouslySetInnerHTML`. Todo texto de usuario se renderiza escapado.
- Exportaciones CSV: **escapar celdas que empiecen con `=`, `+`, `-`, `@`** (inyección de fórmulas).
- Límites de tamaño en textos (`description` ≤ 500).

### 6.7 Modelo de amenazas (resumen)

| Amenaza                                          | Control                                                                 |
| ------------------------------------------------ | ----------------------------------------------------------------------- |
| Acceso cruzado entre negocios (IDOR)             | RLS + validación en RPC + test automatizado en CI                       |
| Empleado adultera su hora                        | Hora del servidor, eventos inmutables, `client_event_id`                |
| Encargado oculta o altera horas                  | Correcciones con motivo; original conservado; auditoría append-only     |
| Fuerza bruta de login                            | Límites de Auth, MFA para admins                                        |
| Invitación robada                                | Token de un solo uso, vencimiento, hash en base                         |
| Fuga de `service_role`                           | Nunca en frontend; secretos en variables de entorno del proveedor       |
| Soporte accediendo a datos                       | Sin acceso por defecto; acceso excepcional registrado (etapa posterior) |
| Inyección de fórmulas en CSV                     | Escape al exportar                                                      |
| Marcar por un compañero (dispositivo compartido) | Fuera del MVP; en el modo kiosco usará PIN personal                     |
| Pérdida de datos                                 | Backups y restauración probada                                          |

### 6.8 Privacidad

- **Minimización:** el MVP no recolecta DNI, domicilio, CUIL, datos de salud, fotos ni geolocalización.
- Texto libre de ausencias limitado y con advertencia de no escribir datos de salud.
- El **cliente (negocio)** decide sobre los datos de sus empleados; NEXO los procesa por su cuenta (contrato de tratamiento a redactar con un profesional).
- Retención de asistencia: **decisión pendiente (DEC-011)**; mientras no se defina, no se borra nada.
- Exportación de datos del negocio disponible al cancelar.
- Verificar región y condiciones de transferencia internacional de los proveedores antes de producción.

---

## 7. Lógica crítica (RPC)

Todas son `SECURITY DEFINER`, validan identidad, negocio y permiso, escriben auditoría y son idempotentes cuando corresponde.

### 7.1 `create_business(p_name, p_timezone)`

Crea negocio, membresía `admin`, sucursal "Principal", entitlements del plan piloto y devuelve `business_id`. Atómica. Registra aceptación de términos.

### 7.2 `clock_in / clock_out(p_business_id, p_client_event_id, p_client_reported_at)`

```sql
create or replace function clock_in(p_business_id uuid, p_client_event_id uuid, p_client_at timestamptz default null)
returns attendance_events language plpgsql security definer set search_path = public as $$
declare emp uuid; last_type attendance_event_type; ev attendance_events;
begin
  emp := my_employee_id(p_business_id);
  if emp is null then raise exception 'No sos empleado activo de este negocio' using errcode='42501'; end if;

  -- idempotencia: si ya existe este client_event_id, devolver el mismo
  select * into ev from attendance_events where business_id=p_business_id and client_event_id=p_client_event_id;
  if found then return ev; end if;

  -- no permitir dos entradas seguidas
  select event_type into last_type from attendance_effective_events
   where business_id=p_business_id and employee_id=emp order by occurred_at desc, id desc limit 1;
  if last_type = 'in' then
    raise exception 'Ya tenés una jornada abierta' using errcode='P0001';
  end if;

  insert into attendance_events (business_id, employee_id, event_type, client_event_id, client_reported_at, source, created_by, shift_id)
  values (p_business_id, emp, 'in', p_client_event_id, p_client_at, 'employee', auth.uid(),
          (select id from shifts s where s.business_id=p_business_id and s.employee_id=emp and s.status='published'
             and now() between s.starts_at - interval '3 hours' and s.ends_at + interval '3 hours'
             order by abs(extract(epoch from (s.starts_at - now()))) limit 1))
  returning * into ev;
  return ev;
end $$;
```

`clock_out` es simétrica (exige última efectiva = `in`).

Códigos de error estables que el frontend traduce a mensajes: `ALREADY_OPEN`, `NO_OPEN_SESSION`, `NOT_EMPLOYEE`, `INACTIVE`.

### 7.3 `manual_punch(p_business_id, p_employee_id, p_type, p_at, p_reason)`

Requiere `attendance.manual_entry` y alcance. Fuente `manager`, motivo obligatorio, valida que no genere secuencia inválida.

### 7.4 `request_correction(...)` y `decide_correction(p_id, p_decision, p_reason)`

Al aprobar: según tipo, inserta evento (`source='correction'`) y, para `edit_time`/`void`, crea override del original; vincula `resulting_event_id`; audita; notifica. Todo en una transacción.

### 7.5 `publish_schedule(p_business_id, p_start, p_end)`

Cambia turnos `draft` → `published`, crea `shift_publications` con `snapshot` (jsonb con todos los turnos del período) y versión incremental, genera notificaciones. Si ya hay publicación previa, marca turnos cambiados como "modificados" (comparando contra el snapshot anterior).

### 7.6 `decide_request(p_id, p_decision, p_reason)`

Aprobar: crea `time_off_blocks` o reasigna turnos (cambio de turno validando que no haya superposición), audita y notifica.

### 7.7 `approve_sessions(p_business_id, p_in_event_ids[])`

Inserta en `attendance_approvals` solo jornadas cerradas dentro del alcance.

### 7.8 `close_period(p_business_id, p_start, p_end)` / `reopen_period(..., p_reason)`

Valida que no haya jornadas abiertas ni sin aprobar (o excluidas explícitamente), guarda `report_snapshot`, bloquea ediciones de asistencia dentro del período (trigger de bloqueo). La reapertura exige motivo y queda auditada.

### 7.9 `hours_report(p_business_id, p_start, p_end, p_filters)`

Devuelve horas planificadas, registradas, diferencias, jornadas pendientes e inconsistencias por empleado. Siempre indica rango, filtros y fecha de generación.

---

## 8. Tiempo y zonas horarias

- Todo instante se guarda en `timestamptz` (UTC internamente).
- La zona del negocio se guarda en `businesses.timezone` (identificador IANA). Por defecto `America/Argentina/Buenos_Aires`.
- Los turnos guardan fecha y hora **locales** y derivan `starts_at/ends_at`. Mostrar siempre con la zona del negocio.
- El cliente **no decide** la hora oficial de una marcación.
- Casos de prueba obligatorios: turno nocturno (22:00–06:00), jornada que cruza medianoche en el reporte semanal, cambio de mes, y un negocio con zona distinta a la del navegador.
- Argentina no aplica horario de verano actualmente [VERIFICAR]; aun así la lógica usa zonas IANA para no depender de ello.

---

## 9. Notificaciones

1. Un evento (publicar, decidir, etc.) inserta filas en `notifications` dentro de la misma transacción.
2. **Realtime** (suscripción por `user_id`) actualiza la campana en la app.
3. Una **Edge Function** (`send-notification-emails`) corre cada pocos minutos por `pg_cron`/scheduler: toma notificaciones con `email_status = 'pending'`, respeta preferencias, envía con Resend, marca `sent`/`failed` con reintentos y _backoff_.
4. Los correos llevan enlace profundo a la pantalla correspondiente. No incluyen datos sensibles más allá de lo necesario.
5. Configurar dominio con SPF, DKIM y DMARC antes del piloto.

### Trabajos programados

| Trabajo                    | Frecuencia   | Qué hace                                                                 |
| -------------------------- | ------------ | ------------------------------------------------------------------------ |
| `flag-missing-out`         | Cada 15 min  | Detecta jornadas abiertas > 16 h y notifica al encargado                 |
| `send-notification-emails` | Cada 2–5 min | Envía mails pendientes                                                   |
| `expire-invitations`       | Diario       | Marca invitaciones vencidas                                              |
| `schedule-reminder`        | Diario       | Recordatorio al encargado si falta publicar la próxima semana (opcional) |

---

## 10. Planes y funciones habilitadas

- `plans` define límites (empleados activos, sucursales) y funciones.
- `business_entitlements(feature_key, enabled, limit_value)` es la fuente que consulta el frontend (`useEntitlement('reports.export')`) y las RPC.
- Al llegar al límite de empleados activos, se bloquea el **alta** con mensaje claro; no se corta el acceso.
- En el piloto, los planes se asignan a mano desde el panel interno o por SQL; el cobro automático (Mercado Pago) es posterior.

---

## 11. Rendimiento

- Listados paginados (por cursor o `range`), nunca "traer todo".
- Consultas siempre filtradas por `business_id` y rango de fechas.
- Índices listados en 5.4 y 5.5; revisar con `EXPLAIN` al tener datos de prueba grandes (generar semilla con 50 negocios × 35 empleados × 3 meses).
- Las políticas RLS usan `(select auth.uid())` para que Postgres evalúe una vez por consulta, y `memberships` tiene índice `(user_id, business_id)`.
- Objetivos iniciales (a validar): pantallas comunes < 2 s en 4G; bundle inicial < 200 kB gzip; marcación completa < 1 s en condiciones normales.
- Code-splitting por ruta; imágenes mínimas; fuentes con `font-display: swap`.

---

## 12. Observabilidad y operación

- Errores de frontend a Sentry (o equivalente) sin datos personales.
- Logs de Edge Functions con `request_id`; sin tokens ni contenido privado.
- Métricas: errores por RPC, latencia, fallos de login, fallos de marcación, fallos de email, estado de backups.
- **Backups:** activar los de Supabase [VERIFICAR plan y retención] y hacer **un simulacro de restauración antes del piloto**.
- Definir RPO/RTO objetivo tentativo (propuesta: RPO ≤ 24 h, RTO ≤ 8 h) y documentarlos.
- Procedimiento de incidentes: canal, responsable, comunicación a clientes; los que afecten datos personales requieren procedimiento revisado legalmente.
- Soporte: página de estado simple y un correo de soporte.

---

## 13. CI/CD y calidad

### Flujo de ramas

`main` (producción) ← PR desde `feature/*` con revisión (auto-revisión documentada si sos solo vos). Cada PR despliega un _preview_ en Vercel apuntando a staging.

### Pipeline (GitHub Actions)

1. Instalar y cachear dependencias.
2. Lint (ESLint) + formato (Prettier) + `tsc --noEmit`.
3. Tests unitarios (Vitest).
4. Levantar Supabase local, aplicar migraciones y semilla.
5. **Tests de base (pgTAP): RLS, aislamiento, inmutabilidad, superposición, idempotencia.**
6. Verificar que los tipos generados no cambian (`supabase gen types` + `git diff --exit-code`).
7. Build.
8. E2E Cypress sobre el preview (solo en `main` o manual).
9. Escaneo de dependencias (`npm audit` / Dependabot).

### Migraciones

- Archivos SQL numerados, nunca editar una migración aplicada.
- Siempre con `down` documentado o plan de reversión en el PR.
- Probar migraciones sobre una copia de staging antes de producción.

### Variables de entorno

```text
# Frontend (públicas)
VITE_SUPABASE_URL=
VITE_SUPABASE_ANON_KEY=
VITE_APP_URL=

# Edge Functions / CI (secretas)
SUPABASE_SERVICE_ROLE_KEY=     # solo servidor
RESEND_API_KEY=
EMAIL_FROM=
SENTRY_DSN=
```

`.env.example` sin secretos; los reales en Vercel/Supabase.

---

## 14. Estrategia de pruebas

| Tipo              | Herramienta                               | Qué cubre                                                     |
| ----------------- | ----------------------------------------- | ------------------------------------------------------------- |
| Unitarias         | Vitest                                    | Cálculo de horas, formateo de fechas, esquemas Zod, helpers   |
| Componentes       | Testing Library                           | Formularios, estados, accesibilidad básica                    |
| **Base de datos** | pgTAP / PGlite                            | RLS, funciones, restricciones, inmutabilidad                  |
| Integración       | Vitest + Supabase local                   | RPC de punta a punta                                          |
| E2E               | Cypress                                   | Flujos por rol (ver backlog)                                  |
| Seguridad         | Tests + checklist                         | Acceso cruzado, permisos por rol, CSV injection, invitaciones |
| Usabilidad        | Observación con 3–5 personas              | Tareas con tiempos objetivo                                   |
| Compatibilidad    | Manual + BrowserStack/dispositivos reales | Chrome, Edge, Firefox, Safari (iOS) y Android                 |

### Casos críticos (Dado / Cuando / Entonces)

1. **Aislamiento:** Dado usuarios en negocios A y B, cuando el de A pide filas de B por id, entonces recibe vacío/denegado en **todas** las tablas.
2. **Marcación duplicada:** Dada una jornada abierta, cuando marca entrada de nuevo, entonces se rechaza con `ALREADY_OPEN`.
3. **Idempotencia:** Dado el mismo `client_event_id` enviado dos veces, entonces se crea un solo evento y ambas respuestas son iguales.
4. **Inmutabilidad:** Cuando alguien intenta `UPDATE`/`DELETE` en `attendance_events` o `audit_logs`, entonces falla (incluso con rol privilegiado de la app).
5. **Superposición:** Dos turnos superpuestos del mismo empleado, entonces el segundo se rechaza; turno cortado no superpuesto sí se permite.
6. **Turno nocturno:** 22:00–06:00 se guarda con duración 8 h y aparece en la fecha de inicio.
7. **Corrección:** Al aprobarse, el original queda, el override se crea y el reporte usa el valor corregido.
8. **Cambio publicado:** Modificar un turno publicado crea versión, marca "Modificado" y notifica a la persona.
9. **Permisos de encargado:** Un encargado no puede editar turnos fuera de su sector.
10. **Usuario desactivado:** Con sesión abierta, pierde acceso a ese negocio en la siguiente consulta.
11. **Cierre de período:** No se puede cerrar con jornadas abiertas; tras cerrar, no se pueden editar marcaciones de ese período; la reapertura exige motivo.
12. **Invitación:** Vencida o reutilizada → rechazada.
13. **CSV:** Celdas que empiezan con `=` salen escapadas.
14. **Falla de red al marcar:** la UI muestra "No registrado" y permite reintentar sin duplicar.

### Definición de terminado (DoD)

- Cumple criterios de aceptación.
- Validación en frontend **y** en base.
- Respeta negocio y permisos (con test de RLS si toca una tabla).
- Tests relevantes en verde.
- Sin errores críticos conocidos.
- Estado vacío, carga y error resueltos.
- Accesible (foco, etiquetas, contraste).
- Decisiones relevantes documentadas.
- Desplegado en staging y validado.

---

## 15. Frontend: lineamientos

### Rutas

```text
/login                     /registro                 /recuperar
/invitacion/:token
/onboarding                                   (asistente de primer uso)
/app                       -> redirige según rol
/app/inicio
/app/equipo                /app/equipo/:id
/app/horarios              /app/horarios/publicaciones
/app/asistencia            /app/asistencia/inconsistencias   /app/asistencia/correcciones
/app/solicitudes
/app/reportes              /app/reportes/cierre
/app/notificaciones
/app/auditoria
/app/configuracion/{negocio,sucursales,sectores,puestos,usuarios,plan}
/app/mi/horarios           /app/mi/marcaciones       /app/mi/solicitudes   /app/mi/perfil
```

### Convenciones

- Todos los accesos a datos pasan por hooks de TanStack Query dentro de `features/*/api`. Las pantallas no llaman a `supabase` directamente.
- Claves de consulta: `[feature, businessId, ...params]`.
- Errores de RPC se mapean a mensajes en `shared/lib/errors.ts` (códigos estables).
- Mutaciones de marcación: **sin actualización optimista**; se confirma con la respuesta del servidor.
- Guardas de ruta por rol y por _entitlement_; ocultar un botón nunca reemplaza la validación del servidor.
- Accesibilidad: etiquetas, foco visible, navegación por teclado, estados con texto e ícono, tamaños de toque ≥ 44 px.
- Fechas: utilitarios únicos en `shared/lib/datetime.ts` (zona del negocio).
- Internacionalización: textos en un diccionario `es-AR` para no dispersar copy.

### Marcación: comportamiento esperado

1. Botón grande, deshabilitado mientras envía (evita doble toque).
2. Se genera `client_event_id` (UUID) **antes** de enviar y se reutiliza en reintentos.
3. Éxito → muestra hora oficial devuelta por el servidor.
4. Fallo de red → "No se registró. Tocá Reintentar" y se mantiene el mismo `client_event_id`.
5. Error de regla (`ALREADY_OPEN`, etc.) → mensaje claro y estado actualizado.

---

## 16. PWA y offline

- **Fase 1:** web responsive.
- **Fase 2 (después del Tramo B):** PWA instalable (manifest, íconos, _service worker_ solo para _app shell_). Probar instalación en Android e iOS. Nota: el _push_ web en iOS requiere app instalada; no se usa como canal principal.
- **Offline de marcaciones: no se hace.** Requeriría cola local segura, idempotencia, detección de reloj alterado y resolución de conflictos.
- Evaluable más adelante: consulta offline de horarios ya sincronizados.

---

## 17. Modo kiosco / dispositivo compartido (post-MVP)

Pensado para el local con una tablet. Diseño previsto, sin implementar aún:

- Cuenta de dispositivo del negocio (rol limitado `kiosk`).
- La persona elige su nombre e ingresa **PIN personal** (hash en `employees.pin_hash`) o QR.
- Marcación con `source = 'kiosk'` y bloqueo por intentos fallidos.
- El modelo de datos actual **ya lo soporta** (`attendance_source` incluye `kiosk`).

---

## 18. Lo que NO se hace en el MVP

> El módulo **Costos** (costo laboral estimado) **no es parte del MVP (Tramo A/B)**: se construye después como Tramos C1 a C3. Ver sección 21.

Liquidación de sueldos y recibos · integración con ARCA · biometría o reconocimiento facial · geolocalización obligatoria · offline de marcaciones · aplicación nativa · reglas laborales por convenio · cobro automático de suscripción · WhatsApp · encuestas · modo oscuro.

---

## 19. Riesgos técnicos principales

| Riesgo                                | Mitigación                                                                  |
| ------------------------------------- | --------------------------------------------------------------------------- |
| RLS mal escrita → fuga entre negocios | Deny por defecto, pruebas pgTAP en CI, revisión de cada tabla               |
| Lentitud por RLS con muchos datos     | Índices, `(select auth.uid())`, pruebas con datos grandes                   |
| Complejidad de zona horaria           | Un único módulo de fechas, casos de prueba nocturnos                        |
| Dependencia del proveedor (Supabase)  | Todo en SQL estándar y migraciones versionadas; la salida es mover Postgres |
| Un solo desarrollador                 | Documentación al día, ADR, automatización en CI                             |
| Emails a spam                         | SPF/DKIM/DMARC y dominio propio                                             |
| Alcance creciente                     | Backlog por tramos y regla de control de cambios                            |

---

## 20. Referencias técnicas a consultar al implementar

Documentación vigente de Supabase (RLS, Auth, Edge Functions, `pg_cron`, Realtime, backups) · documentación de TanStack Query, React Router y Vite · OWASP Top 10 y ASVS · WCAG 2.1 · documentación de Resend (dominio y entregabilidad) · base de zonas horarias IANA.

> Fuentes legales y laborales: ver `04_ADMIN_INTERNO.md` (sección de referencias). No están verificadas en este paquete y deben confirmarse con los textos oficiales y un profesional.

---

## 21. Módulo Costos (resumen técnico)

Especificación completa, modelo de datos y reglas en `10_MODULO_COSTOS.md`. Backlog en `09` (BE-11xx) y `08` (FE-11xx).

### 21.1 Piezas

| Pieza                                      | Qué es                                                                                                                                                  | Dónde corre               |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------- |
| `packages/cost-engine`                     | Paquete TypeScript **puro y determinista** que recibe turnos/jornadas, esquemas, reglas, ausencias y feriados y devuelve **líneas de costo explicadas** | Edge Function y navegador |
| `compute-costs`                            | Cálculo oficial de un período (bases: planificado, real, real aprobado)                                                                                 | Edge Function             |
| `project-schedule-cost`                    | Proyección del horario al armarlo (mismo paquete)                                                                                                       | Navegador / Edge Function |
| `my-estimate`                              | Estimación del propio empleado, según el nivel de visibilidad                                                                                           | Edge Function             |
| `export-costs-csv`                         | CSV auditado con escape de fórmulas                                                                                                                     | Edge Function             |
| Tablas `cost_*`, `compensation_*`, `pay_*` | Datos del módulo con RLS y permisos propios                                                                                                             | PostgreSQL                |

### 21.2 Estructura del repositorio (ampliada)

```text
nexo/
├─ apps/web/
├─ packages/
│  └─ cost-engine/            # Motor de costos (TypeScript puro)
│     ├─ src/                 # segmentos, reglas, extras, ausencias, adicionales...
│     ├─ fixtures/golden/     # casos dorados G-01..G-34 (JSON)
│     └─ package.json
├─ supabase/
│  ├─ functions/compute-costs/
│  ├─ functions/my-estimate/
│  ├─ functions/export-costs-csv/
│  └─ migrations/0016..0025
```

### 21.3 Reglas técnicas

1. **El motor no conoce la base de datos ni la red.** Recibe datos ya cargados; devuelve líneas.
2. **Sin valores legales en el código.** Divisores, multiplicadores, tablas de vacaciones y porcentajes son **datos**.
3. **Mismo resultado en servidor y navegador** (caso dorado G-29).
4. **`engine_version`** en cada corrida; un cambio que altere un resultado dorado exige subir la versión.
5. **Importes en `numeric(14,2)`**, redondeo por línea (mitad hacia arriba); nunca `float`.
6. **Tiempo en minutos**, cortes por día local del negocio y por franja.
7. **Corridas congeladas inmodificables** (trigger) al cerrar el período; la reapertura genera una nueva versión.
8. **El empleado nunca lee tablas de costos**; `my-estimate` deriva la identidad del JWT e ignora ids del cuerpo.
9. **No se loguean importes** ni datos personales.
10. **Auditoría** de cambios de tarifa, reglas, políticas, visibilidad y exportaciones.

### 21.4 Funciones por plan (entitlements)

`costs.core` (C1) · `costs.live` (C2: calendario en vivo, simulador, presupuestos) · `costs.templates` (plantillas) · `costs.sales` (C3). Al no estar incluidas, el frontend no las muestra y las RPC devuelven `FEATURE_DISABLED`.

### 21.5 Pruebas del módulo

- **34 casos dorados** del motor (G-01 a G-34) en CI.
- **Pruebas de base:** T-23 a T-30 (aislamiento, visibilidad, congelado, auditoría, exportación).
- **E2E:** E-14 a E-21.
- **Determinismo:** mismo input y `engine_version` → mismo output, en Node y en el navegador.
