# NEXO

**Todo tu equipo, en un solo lugar.**  
Plataforma web _mobile-first_ para organizar turnos, asistencia y solicitudes de equipos chicos, con trazabilidad completa y aislamiento estricto por negocio.

---

## Estructura del monorepo

```text
nexo/
├─ apps/
│  └─ web/                  # SPA React 19 + Vite + TypeScript estricto + Tailwind v3.4
├─ packages/                # Reservado para paquetes puros compartidos (p. ej. cost-engine en C1)
├─ supabase/
│  ├─ migrations/           # SQL versionado en orden secuencial (inmutable una vez aplicado)
│  ├─ functions/            # Edge Functions (Deno)
│  ├─ tests/                # Pruebas de base y aislamiento RLS con pgTAP
│  ├─ seed.sql              # Semilla determinista (100 % datos ficticios)
│  └─ config.toml           # Configuración de Supabase local
├─ docs/
│  ├─ adr/                  # Registro de decisiones de arquitectura (ADR)
│  ├─ branding/             # Logos SVG/PNG, tokens CSS, preset Tailwind y ejemplos visuales
│  ├─ build/                # Scripts Python para regenerar activos y PDFs
│  ├─ md/                   # Documentación canónica (funcional, técnica, marca y backlogs)
│  └─ pdf/                  # Documentación compilada en PDF
├─ AGENTS.md                # Reglas innegociables de seguridad, integridad, UI y flujo de trabajo
├─ package.json             # Scripts globales del monorepo
└─ pnpm-workspace.yaml      # Definición de workspaces pnpm
```

---

## Requisitos previos

- **Git** `>= 2.40`
- **Node.js LTS** `>= 20.0`
- **pnpm** `>= 9.0`
- **Supabase CLI** `>= 2.0`
- **Docker Desktop** (necesario únicamente para correr la base y los servicios de Supabase en local)

> **Nota para Windows PowerShell:** Si al correr `pnpm` o `supabase` aparece el error _«la ejecución de scripts está deshabilitada en este sistema»_, abrí PowerShell y ejecutá una única vez para tu usuario:
>
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```
>
> (Alternativamente podés invocar `pnpm.cmd` y `supabase.cmd`).

---

## Puesta en marcha local (< 15 min)

### 1. Instalar dependencias del monorepo

```bash
pnpm install
```

### 2. Encender Docker Desktop y levantar Supabase local

Supabase local corre dentro de contenedores Docker (PostgreSQL 17, Auth, Studio, Realtime y servidor de emails de prueba).

1. Abrí la aplicación **Docker Desktop** en Windows.
2. Esperá unos segundos hasta que abajo a la izquierda diga **Engine running** (ícono verde). No hace falta tocar nada más dentro de Docker Desktop.
3. En la terminal, desde la raíz del proyecto, corré:

```bash
pnpm db:start
```

_(La primera vez descargará las imágenes oficiales de Supabase y puede demorar algunos minutos; las siguientes arranca en segundos)._

Al terminar, la consola mostrará las URLs y claves locales:

| Servicio local          | URL / Puerto                                              | Para qué sirve                                                           |
| :---------------------- | :-------------------------------------------------------- | :----------------------------------------------------------------------- |
| **API URL**             | `http://127.0.0.1:54321`                                  | Endpoint local al que se conecta el frontend (`VITE_SUPABASE_URL`)       |
| **Database (Postgres)** | `postgresql://postgres:postgres@127.0.0.1:54322/postgres` | Base PostgreSQL 17 local                                                 |
| **Supabase Studio**     | `http://127.0.0.1:54323`                                  | Panel visual para inspeccionar tablas, políticas RLS y usuarios          |
| **Mailpit / Inbucket**  | `http://127.0.0.1:54324`                                  | Bandeja local donde caen los mails de confirmación, reseteo e invitación |

### 3. Configurar variables de entorno locales

1. Consultá las claves locales cuando quieras con:
   ```bash
   pnpm db:status
   ```
2. Copiá `.env.example` como guía para configurar tu `.env.local` (nunca subas archivos `.env` ni claves `service_role` al repositorio).

### 4. Levantar el frontend (disponible desde `FE-001`)

```bash
pnpm dev
```

La aplicación abrirá en `http://localhost:5173`.

---

## Comandos habituales

| Comando          | Descripción                                                                     |
| :--------------- | :------------------------------------------------------------------------------ |
| `pnpm dev`       | Inicia el servidor de desarrollo de `apps/web`                                  |
| `pnpm build`     | Compila todos los paquetes y aplicaciones del monorepo                          |
| `pnpm lint`      | Ejecuta ESLint en todo el workspace                                             |
| `pnpm typecheck` | Verifica tipos con TypeScript estricto (`tsc --noEmit`)                         |
| `pnpm test`      | Corre las pruebas unitarias y de componentes (Vitest)                           |
| `pnpm db:start`  | Inicia los contenedores locales de Supabase (requiere Docker Desktop abierto)   |
| `pnpm db:stop`   | Detiene los contenedores locales de Supabase para liberar memoria               |
| `pnpm db:status` | Muestra URLs y claves activas del entorno local                                 |
| `pnpm db:reset`  | Recrea la base desde cero aplicando todas las migraciones + `supabase/seed.sql` |
| `pnpm db:test`   | Ejecuta la suite `pgTAP` (`supabase/tests/`) validando RLS y aislamiento        |
| `pnpm db:types`  | Regenera `apps/web/src/shared/types/database.ts` desde el esquema local         |

---

## Reglas de seguridad y datos

- **Cero secretos en Git:** `.env` y derivados están ignorados. Jamás usar `SUPABASE_SERVICE_ROLE_KEY` en el cliente web.
- **Datos 100 % ficticios:** prohibido cargar datos personales reales de clientes o empleados en entornos locales, semillas o capturas.
- **Reglas obligatorias de PR:** consultar [AGENTS.md](./AGENTS.md) y la documentación canónica en [docs/md/00_README.md](./docs/md/00_README.md).
