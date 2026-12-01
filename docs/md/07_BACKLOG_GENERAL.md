# NEXO — Backlog de desarrollo (visión general)

**Versión 2.2 · 28 de noviembre de 2026**

**Para:** desarrollador. Este documento ordena el trabajo; el detalle de cada historia está en:

- `08_BACKLOG_FRONTEND.md` (historias `FE-NNN`)
- `09_BACKLOG_BACKEND.md` (historias `BE-NNN`)

Reglas de negocio: `02_DOCUMENTACION_FUNCIONAL.md` · Arquitectura y SQL: `03_DOCUMENTACION_TECNICA.md` · Marca: `01_BRANDING.md` · Alcance canónico: `04_ADMIN_INTERNO.md` (sección 4).

---

## 1. Objetivo del desarrollo

Construir un MVP que permita a un negocio planificar una semana, comunicarla al equipo, registrar asistencia y resolver correcciones y solicitudes desde NEXO, **sin usar otro canal como fuente oficial**. Primero demostrable (Tramo A), después completo para un piloto pago (Tramo B).

## 2. Principios de trabajo

1. **Vertical por feature:** cada feature se hace de punta a punta (migración → RLS → test → RPC → hook → pantalla → test E2E) antes de empezar la siguiente.
2. **La base manda:** reglas críticas (tenant, permisos, hora oficial, inmutabilidad, superposición) en Postgres.
3. **Seguridad antes que funciones:** el test de aislamiento entre negocios existe antes de la primera tabla con datos de clientes.
4. **Nada de alcance escondido:** todo cambio entra al backlog con ID.
5. **Lo que no está en el backlog, no se promete** (ver política de ventas).
6. **Prototipo primero:** las 5 pantallas centrales se validan con personas reales antes de programar todo.

---

## 3. Mapa de épicas

| Épica                               | Frontend | Backend | Tramo            |
| ----------------------------------- | -------- | ------- | ---------------- |
| Fundación y CI                      | FE-0xx   | BE-0xx  | A                |
| Acceso, negocio y permisos          | FE-1xx   | BE-1xx  | A                |
| Equipo e invitaciones               | FE-2xx   | BE-2xx  | A                |
| Horarios y publicación              | FE-3xx   | BE-3xx  | A                |
| Asistencia y correcciones           | FE-4xx   | BE-4xx  | A                |
| Auditoría                           | FE-505   | BE-5xx  | A                |
| Inicio, navegación y avisos         | FE-5xx   | BE-7xx  | A                |
| Solicitudes y bloques               | FE-6xx   | BE-6xx  | B                |
| Reportes y cierre de período        | FE-7xx   | BE-8xx  | B                |
| Planes, calidad, PWA y operación    | FE-8xx   | BE-9xx  | A/B              |
| **Costos** (costo laboral estimado) | FE-11xx  | BE-11xx | **C1 / C2 / C3** |
| Posterior                           | FE-9xx   | BE-10xx | P                |

---

## 4. Estimación total

| Concepto                         | Frontend | Backend |      Total |
| -------------------------------- | -------: | ------: | ---------: |
| Tramo A completo (P0 + P1 + P2)  |   52.0 d |  36.5 d | **88.5 d** |
| Tramo A solo imprescindible (P0) |   42.0 d |  29.5 d | **71.5 d** |
| Tramo B completo                 |   19.5 d |  15.5 d | **35.0 d** |

Con 25 % de colchón y **dedicación completa** (5 días por semana):

| Alcance                     | Días con colchón |  Semanas |
| --------------------------- | ---------------: | -------: |
| Tramo A imprescindible (P0) |             ≈ 89 | **≈ 18** |
| Tramo A completo            |            ≈ 111 |     ≈ 22 |
| Tramo B                     |             ≈ 44 |      ≈ 9 |

A **media jornada** (2,5 días por semana) los plazos se duplican. **Acordar la dedicación real** antes de dar fechas a clientes.

> Las estimaciones se hicieron con granularidad de historia y son iniciales. Medir la velocidad real en las primeras tres semanas y recalcular.

### Módulo Costos (Tramos C1, C2 y C3)

El módulo **Costos** (especificación en `10_MODULO_COSTOS.md`) responde «¿cuánto cuesta cada persona, turno, día y mes?». Es el principal argumento de venta frente a Excel, por eso tiene sus propios tramos.

| Concepto                              | Frontend | Backend |       Total |
| ------------------------------------- | -------: | ------: | ----------: |
| **C1 Costos esenciales** (completo)   |   39.0 d |  41.0 d |  **80.0 d** |
| **C1 solo imprescindible (P0)**       |   31.5 d |  35.0 d |  **66.5 d** |
| **C2 Costos que hacen la diferencia** |   22.0 d |  20.0 d |  **42.0 d** |
| **C3 Gestión avanzada**               |    7.5 d |   7.5 d |  **15.0 d** |
| **Costos completo**                   |   68.5 d |  68.5 d | **137.0 d** |

Con 25 % de colchón y dedicación completa (5 días por semana):

| Alcance                     | Días con colchón |  Semanas |
| --------------------------- | ---------------: | -------: |
| C1 solo imprescindible (P0) |             ≈ 83 | **≈ 17** |
| C1 completo                 |            ≈ 100 |     ≈ 20 |
| C2                          |             ≈ 53 |     ≈ 11 |
| C3                          |             ≈ 19 |      ≈ 4 |

> **Importante:** una primera estimación «a ojo» (35 a 40 días) correspondía a una versión mínima (tarifa × horas + recargos + vista mensual). Con el alcance completo —ausencias con política, vacaciones, adicionales, explicación línea por línea, reportes, comprobante del empleado y seguridad— **C1 suma 80 días**. El motor de cálculo (BE-1110, BE-1111, BE-1117: 13 días) es lo más riesgoso y se prueba con casos dorados.

**Orden recomendado de entrega:** **Tramo A → C1 → resto del Tramo B → C2 → C3.**
C1 no depende de la bandeja de solicitudes del Tramo B: las ausencias se registran directamente (necesita BE-602, la tabla de bloques). C2 necesita el cierre de período (BE-803).

**Validar antes de construir** (barato, desde el piloto): con 2 o 3 negocios, la Lic. en RR. HH. arma **a mano** el costo del mes con las reglas del negocio (planilla guiada) y se mide si **cargarían tarifas reales** y si lo consultarían todas las semanas. Si no, el módulo debe repensarse antes de gastar 80 días.

### Palancas para recortar si hace falta

| Palanca                                                                                                      | Ahorro aprox. | Costo                                                                      |
| ------------------------------------------------------------------------------------------------------------ | ------------: | -------------------------------------------------------------------------- |
| Usar una librería de componentes accesibles (p. ej. shadcn/ui) en lugar de construir todo el UI kit (FE-005) |       1 a 2 d | Personalizar a la marca                                                    |
| Solo notificaciones in-app en Tramo A; email después (BE-702, BE-203 envío)                                  |       2 a 3 d | Los empleados no reciben mail; las invitaciones se pasan por enlace manual |
| Dejar importación CSV (BE-205/FE-205) para Tramo B                                                           |           3 d | Alta manual de empleados en el piloto                                      |
| Dejar "visto" y publicaciones históricas (BE-306, FE-306)                                                    |           1 d | Menos constancia de recepción                                              |
| Dejar aprobación de jornadas (BE-407/FE-408) para B                                                          |           2 d | El cierre de período se hace después                                       |
| No hacer onboarding guiado (FE-105) en A                                                                     |           1 d | El primer uso es más seco                                                  |
| Cargar a mano el plan en SQL (sin pantalla de plan)                                                          |  ya está en B | –                                                                          |

Aplicar las palancas **en orden de menor costo** y registrarlo como decisión (`DEC-0XX`).
**Palancas específicas de Costos**

| Palanca                                                              | Ahorro aprox. | Costo                                         |
| -------------------------------------------------------------------- | ------------: | --------------------------------------------- |
| Dejar vacaciones con saldo (BE-1109, FE-1108) para después de C1     |         5.5 d | Vacaciones solo como bloques en el calendario |
| Dejar la exportación y el reporte para el contador (BE-1114) para C2 |         1.5 d | Se consulta en pantalla                       |
| Dejar «Mi estimación» (BE-1115, FE-1113) para C2                     |         4.5 d | El empleado no ve el comprobante todavía      |
| Dejar provisiones y costo del empleador (parte de BE-1111)           |           1 d | El dueño suma esos porcentajes por su cuenta  |
| Asistente de configuración (FE-1102) en C2                           |           2 d | Configuración manual al principio             |
| Plantillas de reglas (BE-1124, FE-1121)                              |           6 d | El negocio carga sus reglas a mano            |
| Ventas y dotación (C3)                                               |          15 d | Se deja para cuando haya demanda              |

---

## 5. Orden de implementación (cortes verticales)

Cada corte termina con algo **demostrable**. Se listan los IDs a construir en cada uno.

### Corte 0 — Fundación y prototipo

**Salida:** repositorio, CI, entornos, prototipo de las 5 pantallas probado con 3 a 5 personas.
`BE-001, BE-002, BE-003, BE-004, BE-005` · `FE-001, FE-002, FE-003, FE-006, FE-008` · prototipo en Figma o en HTML.

### Corte 1 — Cuentas, negocio y permisos

**Salida:** una persona se registra, crea un negocio y entra como administrador; dos negocios están aislados (con test automatizado).
`BE-101, BE-102, BE-103, BE-104, BE-902, BE-105, BE-106` · `FE-004, FE-005, FE-007, FE-101, FE-102, FE-103, FE-201`

### Corte 2 — Equipo e invitaciones

**Salida:** el administrador carga personas, invita y cada una activa su cuenta; el encargado solo ve su alcance.
`BE-201, BE-202, BE-203, BE-206, BE-107, BE-204` · `FE-104, FE-202, FE-203, FE-204, FE-206, FE-207`

### Corte 3 — Horarios y publicación

**Salida:** se arma y publica una semana; el empleado la ve en el celular. **Primera demo real.**
`BE-301, BE-302, BE-304, BE-305, BE-306, BE-701` · `FE-301, FE-302, FE-303, FE-304, FE-305, FE-306, FE-307, FE-501, FE-503, FE-504`

### Corte 4 — Asistencia y correcciones

**Salida:** el empleado marca; el encargado resuelve olvidos con correcciones; todo queda auditado.
`BE-401, BE-402, BE-403, BE-404, BE-405, BE-406, BE-407, BE-408, BE-501, BE-502` · `FE-401, FE-402, FE-403, FE-404, FE-405, FE-406, FE-407, FE-408, FE-502, FE-505`

### Corte 5 — Avisos por email y cierre del Tramo A

**Salida:** emails de publicación y cambio; importación de empleados; onboarding; revisión de accesibilidad y E2E del Tramo A.
`BE-702, BE-205` · `FE-105, FE-205, FE-106, FE-801 (parte A), FE-802`

> **Tramo A terminado = listo para piloto con datos reales**, siempre que se hayan cumplido el simulacro de restauración (BE-903), la revisión de seguridad (BE-905) y los documentos legales (ver `04_ADMIN_INTERNO.md`, sección 16).

### Corte 6 — Solicitudes y bloques _(Tramo B)_

`BE-601, BE-602, BE-603, BE-604, BE-605, BE-303` · `FE-601, FE-602, FE-603, FE-604, FE-605`

### Corte 7 — Reportes y cierre _(Tramo B)_

`BE-801, BE-802, BE-803` · `FE-701, FE-702, FE-703, FE-704`

### Corte 8 — Operación, plan y PWA _(Tramo B)_

`BE-703, BE-704, BE-901, BE-904, BE-906` · `FE-801 (parte B), FE-803, FE-804, FE-805, FE-806, FE-807`

> Nota: `BE-903` y `BE-905` se ejecutan **antes** del primer piloto con datos reales aunque estén en Tramo B.

---

### Cortes del módulo Costos

> Se construyen **después del Tramo A**. Cada corte termina con algo demostrable.

**Corte C1-a — Datos base de costos**
Se puede cargar cómo se paga a cada persona y qué reglas aplica el negocio.
`BE-1101, BE-1102, BE-1103, BE-1104, BE-1105, BE-1106` · `FE-1101, FE-1102, FE-1103, FE-1104, FE-1105, FE-1109`

**Corte C1-b — El motor**
Primer costo estimado de una persona con su explicación. **Hito más importante del módulo.**
`BE-1110, BE-1111, BE-1117, BE-1112` · `FE-1111`

**Corte C1-c — Ausencias, vacaciones, reportes y comprobante**
`BE-1107, BE-1108, BE-1109, BE-1113, BE-1114, BE-1115, BE-1116` · `FE-1106, FE-1107, FE-1108, FE-1110, FE-1112, FE-1113, FE-1114`

**Corte C2-a — Costo en vivo y presupuestos**
`BE-1118, BE-1119` · `FE-1115, FE-1117`

**Corte C2-b — Lo que marca la diferencia**
`BE-1120, BE-1121, BE-1122, BE-1123, BE-1124, BE-1125` · `FE-1116, FE-1118, FE-1119, FE-1120, FE-1121, FE-1122`

**Corte C3 — Gestión avanzada**
`BE-1126, BE-1127, BE-1128` · `FE-1123, FE-1124, FE-1125`

> `BE-602` (bloques) se adelanta antes de C1; `BE-803` (cierre) antes de C2.

---

## 6. Dependencias críticas (camino crítico)

```mermaid
flowchart LR
    A[BE-001..005 Fundación] --> B[BE-101..105 Negocio y permisos]
    B --> T[BE-106 Tests de aislamiento]
    B --> C[BE-201..206 Equipo]
    C --> D[BE-301..305 Horarios]
    C --> E[BE-401..406 Asistencia]
    D --> F[BE-701/702 Notificaciones]
    E --> G[BE-501 Auditoría]
    E --> H[BE-801..803 Reportes y cierre]
    C --> I[BE-601..605 Solicitudes]
```

Lo que **no se puede saltear**: BE-103 (permisos) → BE-106 (aislamiento) → todo lo demás. Cualquier tabla que se agregue después **entra al test de aislamiento**.

---

## 7. Criterios de aceptación del MVP

### Tramo A

- [ ] Un negocio se registra y configura su equipo.
- [ ] Un empleado activa su cuenta por invitación.
- [ ] El administrador crea y publica turnos; el empleado los ve desde el celular.
- [ ] Un turno superpuesto es rechazado; un turno nocturno se guarda correctamente.
- [ ] El empleado marca entrada y salida; un fallo de red se muestra como "No se registró" y el reintento no duplica.
- [ ] El encargado carga una marcación con motivo.
- [ ] Las correcciones conservan el original y quedan auditadas.
- [ ] El encargado solo opera sobre su alcance.
- [ ] **No hay acceso cruzado entre negocios** (suite pgTAP y E2E en verde en CI).
- [ ] La app funciona en Chrome, Edge, Firefox, Safari (iOS) y Android Chrome.
- [ ] Hay backups y se probó una restauración.
- [ ] Existen términos, privacidad y contrato de tratamiento de datos antes de operar con datos reales.

### Tramo B (agrega)

- [ ] Las solicitudes se crean, aprueban y rechazan con notificación.
- [ ] Los francos y ausencias aparecen en el calendario.
- [ ] Los reportes distinguen registros pendientes de aprobados e indican rango y fecha de generación.
- [ ] La exportación respeta permisos y escapa fórmulas.
- [ ] Un período se cierra y se reabre con motivo.
- [ ] Un negocio completa **una semana entera** de operación sin usar otro canal como fuente oficial.

### Tramo C (Costos)

**C1**

- [ ] Se carga el esquema de pago (hora, día o mes) con vigencias y se conserva el historial.
- [ ] El negocio define reglas de recargo y de horas extra; se ve una vista previa de su efecto.
- [ ] Los costos de los **ejemplos A, B y C del doc 10** dan exactamente los importes indicados (casos dorados G-01 a G-28).
- [ ] Cada línea del costo se explica (horas, tarifa, multiplicador, regla, fórmula).
- [ ] Las ausencias se clasifican (avisó / justificada) y se aplica la política del negocio.
- [ ] Una persona sin tarifa se advierte y **nunca** recibe un importe inventado.
- [ ] Un encargado sin permiso **no ve ningún importe** por pantalla, red ni exportación.
- [ ] El empleado ve «Mi estimación» solo si el negocio lo habilita y solo la propia.
- [ ] Toda pantalla con importes lleva el rótulo «Estimación».
- [ ] La exportación respeta permisos y escapa fórmulas.

**C2**

- [ ] El calendario muestra el costo proyectado y se actualiza al mover un turno (< 300 ms).
- [ ] El ejemplo D (proyección y desvío +6,25 %) y el E (planificado vs. real) dan los importes esperados.
- [ ] Las alertas de presupuesto y horas extra funcionan sin calificar.
- [ ] Al cerrar el período se congelan los costos; al reabrir queda una nueva versión.
- [ ] Cambiar una regla o tarifa no altera períodos cerrados.

**Usabilidad de Costos**

- [ ] Un administrador carga la tarifa de una persona y ve su costo del mes en menos de 3 minutos.
- [ ] Un administrador entiende de dónde sale un importe sin ayuda (prueba con 3 personas).

### Usabilidad (con 3 a 5 personas)

- [ ] Un empleado marca entrada sin ayuda en menos de 30 s.
- [ ] Un administrador arma y publica una semana de 10 personas en menos de 10 min.
- [ ] Un encargado resuelve una corrección en menos de 1 min.

---

## 8. Definition of Done global

Una historia está terminada cuando:

1. Cumple sus criterios de aceptación.
2. Tiene validación en frontend **y** en base.
3. Respeta negocio y permisos; si toca una tabla, tiene test de RLS.
4. Tiene los tests que correspondan (unitario, base, E2E).
5. Resuelve estados vacío, carga y error.
6. Es accesible (foco, etiquetas, contraste, teclado).
7. Está auditada si es una acción sensible.
8. Tipos TS regenerados y CI en verde.
9. Pasó revisión (de otra persona o auto-revisión documentada con _checklist_).
10. Está desplegada en staging y validada.
11. Si cambió un contrato o una decisión, se actualizó la documentación.

---

## 9. Tablero sugerido

Columnas: **Backlog → Listo para empezar → En curso → En revisión → En staging → Hecho**.

- Límite de trabajo en curso: **2 historias** a la vez.
- Etiquetas: `FE`, `BE`, `Tramo A/B`, `P0/P1/P2`, `Bug`, `Mejora`, `Seguridad`.
- Cada historia enlaza su ID, sus criterios y los tests.
- **Reunión semanal de 30 min con la Lic. en RR. HH.** para revisar lo hecho en términos de uso real.

### Plantilla de historia

```text
ID:
Épica / Tramo / Prioridad / Estimación:
Título:
Como [rol] quiero [acción] para [beneficio]

Criterios de aceptación:
- Dado ... cuando ... entonces ...

Permisos requeridos:
Validaciones:
Errores esperados (códigos):
Auditoría requerida:
Tablas / RPC / pantallas involucradas:
Dependencias:
Tests (base / unitario / E2E):
Estado:
```

---

## 10. Control de cambios

Todo pedido nuevo se clasifica:

| Tipo                    | Qué es                    | Qué se hace                                                 |
| ----------------------- | ------------------------- | ----------------------------------------------------------- |
| **Bug**                 | No cumple lo acordado     | Se arregla; prioridad según gravedad                        |
| **Mejora**              | Optimiza algo existente   | Se prioriza contra el backlog                               |
| **Nueva funcionalidad** | Algo que no existe        | Se estima, se prioriza y puede requerir decisión de alcance |
| **Personalización**     | Pedido de un solo cliente | Puede tener costo o quedar fuera del producto estándar      |

Nada entra a una fecha de entrega sin revisar impacto en **tiempo, costo, seguridad y pruebas**.

---

## 11. Datos de prueba

Siempre **ficticios**. La semilla (`BE-002`) debe incluir:

- Dos negocios (A y B), cada uno con administrador, encargado y empleados.
- Empleado activo y empleado desactivado.
- Encargado con alcance limitado a un sector.
- Turnos diurnos, uno nocturno (22:00–06:00) y un turno cortado.
- Una semana con una superposición intentada.
- Una jornada completa, una abierta, una con falta de salida y una salida huérfana.
- Una corrección pendiente y una aprobada.
- Una invitación vigente, una vencida y una usada.

Nunca cargar datos reales en local ni en staging.

---

## 12. Riesgos de desarrollo

| Riesgo                                         | Mitigación                                                                          |
| ---------------------------------------------- | ----------------------------------------------------------------------------------- |
| Subestimar el esfuerzo (un solo desarrollador) | Medir velocidad real, colchón del 25 %, palancas para recortar                      |
| RLS con errores sutiles                        | Test automático por tabla en CI, deny por defecto                                   |
| Cuello de botella en el calendario móvil       | Prototipar la vista de día en las primeras semanas                                  |
| Zona horaria y turnos nocturnos                | Un único módulo de fechas, casos de prueba obligatorios                             |
| Entregabilidad de email                        | Dominio con SPF/DKIM/DMARC antes del piloto                                         |
| Cambios de alcance durante el piloto           | Control de cambios y lista priorizada                                               |
| Agotamiento                                    | Límite de 2 historias en curso, ritmo semanal, no sumar funciones fuera del backlog |

---

## 13. Qué NO se construye en el MVP

Liquidación de sueldos y recibos · integración con ARCA · biometría o reconocimiento facial · geolocalización obligatoria · marcación offline · aplicación nativa · reglas laborales por convenio · cobro automático · WhatsApp · encuestas · adelantos · modo oscuro. **Costos** (costo laboral estimado) **no** es MVP: es el módulo central posterior al Tramo A (ver Tramos C1 a C3). Nunca se construye una liquidación definitiva ni recibos.

Estas funciones requieren validar la demanda y, en varios casos, revisión legal y laboral antes de diseñarlas.
