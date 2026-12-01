# NEXO — Documentación funcional (no técnica)

**Versión 2.2 · 28 de noviembre de 2026**

**Para:** equipo fundador, ventas, RR. HH., diseño, clientes piloto.

**Dueña del documento:** responsable de RR. HH. (con apoyo del desarrollador).

> **Nota sobre las reglas de dominio.** Las secciones marcadas **[VALIDAR RR. HH.]** son propuestas de trabajo para que las revise la Lic. en RR. HH. antes de programarlas. Las que tienen impacto laboral o legal deben además pasar por un contador o abogado laboralista. Este documento no es asesoramiento jurídico, contable ni laboral.

---

## 1. Qué es NEXO

NEXO es una plataforma web, pensada para el celular, que ayuda a negocios con equipos chicos a organizar **turnos, asistencia y solicitudes** en un solo lugar, reemplazando planillas, mensajes sueltos y cuadernos.

Se complementa con **NEXO Acompaña**, un servicio profesional separado de asistencia organizacional y administrativa en RR. HH.

### Qué problema resuelve

En muchos negocios chicos el personal se gestiona con planillas, WhatsApp y la memoria del encargado. Eso produce:

- Horarios duplicados o contradictorios.
- Dudas sobre quién trabaja cada día.
- Asistencia incompleta o difícil de verificar.
- Pedidos de cambio y ausencias perdidos en chats.
- Horas difíciles de consolidar a fin de mes.
- Ninguna forma de reconstruir qué pasó y quién lo cambió.
- **Nadie sabe cuánto cuesta cada persona, turno o mes hasta que se liquida**, cuando ya no se puede cambiar nada.
- Los recargos, las horas extra, las ausencias y los adicionales se calculan a mano en planillas que hay que rehacer todos los meses.

### Qué NO es NEXO

- **No es un sistema de liquidación de sueldos ni emite recibos.** El módulo **Costos** muestra una **estimación de gestión** del costo del equipo con las reglas que define cada negocio; la liquidación sigue en manos de su contador.
- No calcula aportes, retenciones ni cargas oficiales, y no determina qué corresponde pagar por ley.
- No pregunta ni registra la situación registral de las personas, y no tiene un «modo sin reglas».
- No registra trabajadores ante ARCA ni certifica su situación registral.
- No es asesoramiento legal, contable ni laboral.
- No usa biometría, reconocimiento facial ni vigilancia.
- No determina por sí solo si una ausencia está justificada.

---

## 2. A quién va dirigido

### Cliente ideal inicial

- Entre 5 y 35 personas (hipótesis de posicionamiento, no límite técnico).
- Turnos, horarios rotativos o jornadas variables.
- El dueño o encargado organiza al equipo personalmente.
- Hoy usa WhatsApp, planillas o papel.
- Puede decidir la compra sin trámites largos.
- Está dispuesto a probar durante algunas semanas.

### Rubros a evaluar (elegir **uno** primero)

| Prioridad | Rubro                              | Por qué                                                |
| --------- | ---------------------------------- | ------------------------------------------------------ |
| 1         | Cafeterías, restaurantes, bares    | Turnos, francos, reemplazos, alta rotación de horarios |
| 2         | Comercio minorista                 | Cobertura de horarios, varios empleados por local      |
| 3         | Panaderías y locales de producción | Jornadas tempranas, equipos por sector                 |
| 4         | Hoteles y alojamientos chicos      | Cobertura por franjas                                  |
| 5         | Gimnasios y centros recreativos    | Recepción, mantenimiento, clases                       |
| 6         | Servicios y mantenimiento          | Equipos distribuidos                                   |

**Sugerencia de partida:** gastronomía, a confirmar con las entrevistas. Elegir por evidencia (intensidad del problema, acceso a compradores, voluntad de pago), no por atractivo.

### Segmentos que se dejan para después

Empresas grandes con muchas capas de aprobación, nóminas muy complejas que exijan payroll desde el día uno, empresas que exijan biometría o GPS obligatorio, organismos públicos, integraciones con ERP propietarios.

---

## 3. Personas

### Persona A — Dueño que gestiona todo

Negocio de 8 a 20 personas. Organiza horarios, cambios y ausencias él mismo. Recibe mensajes a toda hora. **Valora** rapidez, verlo desde el celular, precio previsible y **saber cuánto le cuesta su equipo antes de publicar el horario**.
_Mensaje:_ "Organizá horarios, asistencia y solicitudes de tu equipo en un solo lugar."

### Persona B — Encargado operativo

Maneja el día a día; no decide el presupuesto. Confirma quién viene y resuelve reemplazos. **Valora** calendario claro, alertas, corregir fácil.
_Mensaje:_ "Dejá de perseguir mensajes y de tener tres versiones del cronograma."

### Persona C — Administración / contador

Junta horas y novedades para el cierre. Recibe datos tarde, incompletos o en distintos formatos. **Valora** exportaciones y registros consistentes.
_Mensaje:_ "Llegá al cierre con horas y novedades ordenadas para revisar."

### Persona D — Empleado _(nueva en esta versión)_

Persona de 18 a 55 años, usa el celular todo el día, quizás con datos limitados, a veces sin email propio. Hoy se entera del horario por un chat o una foto, y si hay una diferencia de horas no tiene cómo demostrar qué hizo. **Valora** saber su horario sin preguntar, tener **comprobante de sus horas**, avisar una ausencia sin vueltas.
_Mensaje al empleado:_ "Tu horario y tus horas, siempre a mano. Sin preguntar."

> **Por qué importa:** si el empleado no adopta la herramienta, el producto no funciona. Su beneficio concreto (horario claro + comprobante) tiene que estar explícito al presentar NEXO al equipo.

### Persona E — Profesional de RR. HH. / contador aliado

Atiende a varios negocios chicos. **Valora** información ordenada y acceso autorizado.

---

## 4. Módulos del producto

| Módulo                        | Qué resuelve                                                                                                                                                  | Entra en                        |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| Negocio y configuración       | Crear el espacio del negocio, sucursales, sectores, puestos                                                                                                   | Tramo A                         |
| Equipo                        | Alta, edición, desactivación de personas                                                                                                                      | Tramo A                         |
| Horarios                      | Planificar, publicar y modificar turnos                                                                                                                       | Tramo A                         |
| Asistencia                    | Marcar entrada/salida, cargar manualmente, corregir                                                                                                           | Tramo A                         |
| Auditoría                     | Historial de quién hizo qué                                                                                                                                   | Tramo A                         |
| Solicitudes y novedades       | Cambios de turno, ausencias, francos, vacaciones, marcación olvidada                                                                                          | Tramo B                         |
| Notificaciones                | Avisos dentro de la app y por email                                                                                                                           | Tramo A (básico) / B (completo) |
| Reportes y exportación        | Horas, diferencias, pendientes, CSV                                                                                                                           | Tramo B                         |
| Cierre de período             | Dejar un período revisado y congelado                                                                                                                         | Tramo B                         |
| **Costos**                    | **Estimar cuánto cuesta cada persona, turno, día y mes** (esquema de pago, recargos, extras, adicionales, ausencias, vacaciones, explicación línea por línea) | **Tramos C1 a C3**              |
| ~~Preliquidación estimativa~~ | Reemplazada por **Costos**                                                                                                                                    | –                               |
| Adelantos                     | Registrar movimientos informados                                                                                                                              | Etapa 2                         |
| Clima laboral                 | Encuestas                                                                                                                                                     | Etapa 2/3                       |
| Alertas informativas          | Avisos de situaciones a revisar                                                                                                                               | Gradual                         |
| NEXO Acompaña (en la app)     | Pedir y seguir servicios profesionales                                                                                                                        | Etapa 2 (antes: manual)         |

**Definición de los tramos:**

- **Tramo A (MVP demostrable):** acceso, negocio, equipo, horarios, publicación, vista del empleado, marcación, corrección, auditoría.
- **Tramo B (MVP completo para piloto pago):** solicitudes, reportes, exportación, cierre de período, notificaciones completas.
- **Tramo C1 (Costos esenciales):** esquema de pago por persona, reglas de recargo y horas extra, adicionales y beneficios, política de ausencias, vacaciones con saldo informativo, costo por hora/día/mes con explicación, «Mi estimación».
- **Tramo C2 (Costos que hacen la diferencia):** costo en vivo en el calendario, simulador, presupuestos y alertas, panel, planificado vs. real, actualización masiva de tarifas, plantillas.
- **Tramo C3 (Gestión avanzada):** ventas y costo laboral sobre ventas, dotación objetivo, rotación.

Orden de entrega: **A → C1 → resto de B → C2 → C3.** Detalle completo en `10_MODULO_COSTOS.md`.

---

## 5. Roles y qué puede hacer cada uno

NEXO arranca con **tres roles fijos**:

| Rol               | Descripción                                                                                                                                                                                               |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Administrador** | Control total de su negocio: configuración, equipo, horarios, asistencia, solicitudes, reportes, plan. Puede haber más de uno; siempre debe quedar al menos uno.                                          |
| **Encargado**     | Gestiona la operación de **los sectores/sucursales que le asigne el administrador**: horarios, carga manual, aprobación de solicitudes y correcciones. No ve plan, facturación ni configuración sensible. |
| **Empleado**      | Ve **su** horario (y el del equipo publicado), marca, ve **sus** marcaciones y horas, hace solicitudes.                                                                                                   |

Roles futuros: Profesional de RR. HH. externo y Contador externo (acceso por invitación, con alcance y vencimiento), y Administrador de plataforma (soporte, sin ver datos de clientes salvo acceso excepcional registrado).

### Matriz de permisos (MVP)

| Acción                                            |       Admin        |               Encargado               |                   Empleado                    |
| ------------------------------------------------- | :----------------: | :-----------------------------------: | :-------------------------------------------: |
| Configurar negocio, sucursales, sectores, puestos |         Sí         |                  No                   |                      No                       |
| Gestionar plan y suscripción                      |         Sí         |                  No                   |                      No                       |
| Crear/editar/desactivar empleados                 |         Sí         | Solo en sus sectores (sin desactivar) |                      No                       |
| Ver equipo                                        |        Todo        |             Sus sectores              |         Nombres del equipo publicado          |
| Crear/editar/cancelar turnos                      |         Sí         |             Sus sectores              |                      No                       |
| Publicar cronograma                               |         Sí         |      Sí, si el admin lo habilita      |                      No                       |
| Ver horario propio                                |         Sí         |                  Sí                   |                      Sí                       |
| Ver horario del equipo (publicado)                |         Sí         |                  Sí                   |                      Sí                       |
| Marcar entrada/salida propia                      | Sí, si es empleado |          Sí, si es empleado           |                      Sí                       |
| Cargar marcación manual                           |         Sí         |             Sus sectores              |                      No                       |
| Pedir corrección de marcación propia              |         Sí         |                  Sí                   |                      Sí                       |
| Aprobar/rechazar correcciones                     |         Sí         |             Sus sectores              |                      No                       |
| Crear solicitudes propias                         |         Sí         |                  Sí                   |                      Sí                       |
| Aprobar/rechazar solicitudes                      |         Sí         |             Sus sectores              |                      No                       |
| Ver reportes de horas                             |        Todo        |             Sus sectores              |                 Solo propias                  |
| Ver tarifas y costos (Costos)                     |        Todo        |   **No** por defecto (configurable)   | Solo su estimación, si el negocio la habilita |
| Configurar reglas de pago                         |         Sí         |                  No                   |                      No                       |
| Clasificar ausencias (avisó / justificada)        |         Sí         |             Sus sectores              |                      No                       |
| Exportar reportes                                 |         Sí         |             Sus sectores              |                      No                       |
| Cerrar/reabrir período                            |         Sí         |                  No                   |                      No                       |
| Ver historial de auditoría                        |        Todo        |             Sus sectores              |                      No                       |

---

## 6. Reglas de dominio **[VALIDAR RR. HH.]**

Esta es la parte que más necesita la mirada de RR. HH. Cada regla indica la **propuesta** y la **pregunta a resolver**.

### 6.1 Turno

- Un turno tiene: persona, fecha, hora de inicio, hora de fin, sucursal, sector (opcional), pausa en minutos (opcional, informativa), nota.
- Puede cruzar la medianoche (ej.: 22:00 a 06:00). Pertenece a la **fecha en que empieza**.
- **Estados:** Borrador → Publicado → (Modificado) → Cancelado.
- **Un mismo empleado no puede tener dos turnos superpuestos.** NEXO lo impide al guardar.
- **Turno cortado** (ej.: 11:00–15:00 y 19:00–23:00 el mismo día) = dos turnos distintos de la misma persona, no superpuestos.
- _Pregunta:_ ¿se necesita mostrar un aviso cuando hay menos de X horas entre el fin de un turno y el inicio del siguiente? **Propuesta:** en el MVP no se calcula descanso mínimo ni se emiten alertas legales; se deja para una etapa con regla revisada profesionalmente.

### 6.2 Publicación

- Publicar = fijar la **versión oficial** del cronograma de un período y avisar al equipo.
- Cada publicación guarda una **foto** (qué turnos había en ese momento).
- Si se modifica un turno ya publicado, el turno queda "Modificado", se avisa a la persona afectada y se registra el cambio.
- El empleado puede marcar **"Visto"** sobre su cronograma o cambio. Sirve como constancia de que lo recibió.
- _Pregunta:_ ¿con cuánta anticipación mínima debería publicarse el cronograma? **Propuesta:** configurable por negocio, solo como recordatorio al encargado, sin bloqueo.

### 6.3 Marcación y jornada

- Una **marcación** es un evento: _entrada_ o _salida_. La hora oficial la fija **el servidor**, no el celular.
- Una **jornada** es el par entrada → salida de una persona.
- **Estados de una jornada:**

| Estado       | Significado                                |
| ------------ | ------------------------------------------ |
| En curso     | Hay entrada, todavía no hay salida         |
| Falta salida | Pasó el tiempo límite sin salida (ver 6.4) |
| Pendiente    | Completa, esperando aprobación             |
| Aprobada     | Revisada y aprobada por el responsable     |

- No se permiten dos entradas seguidas sin salida: la segunda se rechaza con un mensaje claro.
- Una salida sin entrada abierta se rechaza y se ofrece "Pedir corrección".
- **Se registran horas exactas. No hay redondeo ni tolerancias automáticas en el MVP.**
- _Pregunta:_ ¿el rubro elegido usa tolerancias (ej.: 10 minutos de llegada)? **Propuesta:** si se necesitan, se definen como regla visible del negocio, se aplican solo en reportes (nunca sobre el registro original) y las revisa un profesional.
- Se puede marcar **sin turno asignado** (queda registrado y señalado como "sin turno").
- Se puede marcar **fuera de la franja** del turno; se registra tal cual y el reporte muestra la diferencia, sin interpretarla como infracción.

### 6.4 Jornada abierta olvidada

- Si una jornada lleva abierta más de **N horas** (propuesta: **16 h**, configurable), pasa a **Falta salida** y se avisa al encargado.
- **Nunca se cierra sola con una hora inventada.** Un responsable debe resolverla con una corrección (ver 6.5).

### 6.5 Corrección de asistencia

Tres tipos:

1. **Agregar marcación olvidada** (no hay evento original).
2. **Cambiar la hora** de una marcación existente.
3. **Anular** una marcación (error, duplicado).

Flujo: el empleado (o el encargado) propone → el responsable aprueba o rechaza con motivo → si se aprueba, se crea el registro corregido **vinculado** al original.

**Regla central: el registro original nunca se borra ni se pisa.** Se conserva, se marca como reemplazado y queda visible en el historial.

### 6.6 Carga manual por el encargado

Permitida cuando hay una incidencia (se olvidó, no tenía celular, falló el sistema). Exige **motivo**. Queda marcada como "Carga manual" con autor y fecha.

### 6.7 Solicitudes

| Tipo               | Qué hace al aprobarse                                                                                                                            |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Cambio de turno    | Intercambia o reasigna el turno (ver 6.8)                                                                                                        |
| Ausencia informada | Crea un bloque de "ausencia" en el calendario, con **categoría, ¿avisó? y ¿justificada?** (la política del negocio define su efecto en el costo) |
| Franco             | Crea un bloque de "franco"                                                                                                                       |
| Vacaciones         | Crea un bloque de "vacaciones" (con **saldo informativo** de días según la tabla que cargue el negocio)                                          |
| Marcación olvidada | Abre el flujo de corrección tipo 1                                                                                                               |
| Otra               | Solo deja constancia                                                                                                                             |

- **Estados:** Pendiente, Aprobada, Rechazada, Cancelada (por quien la creó, mientras esté pendiente).
- **Motivo de ausencia:** se elige de una **lista cerrada** (ej.: "Personal", "Trámite", "Familiar", "Estudio", "Otro"). El texto libre es opcional y se advierte: **"No escribas datos de salud. Si es un tema médico, hablalo directamente con tu encargado."**
- **Aprobar una solicitud en NEXO es una decisión administrativa.** No determina si la ausencia está justificada legalmente ni qué corresponde pagar.
- _Pregunta:_ ¿qué categorías de ausencia reales usa el rubro? Ajustar la lista cerrada con las entrevistas.

### 6.8 Cambio de turno entre personas

- El empleado A pide cambiar su turno con el empleado B (o pide que lo cubran).
- B debe **aceptar**; luego el responsable **aprueba**.
- Al aprobarse, NEXO reasigna los turnos, registra el cambio y avisa a ambos.
- Si B no tiene disponibilidad (turno superpuesto o ausencia), NEXO no deja aceptar.

### 6.9 Francos, vacaciones y feriados

- Francos y vacaciones aprobados se ven en el calendario como **bloques** y bloquean la asignación de turnos a esa persona esos días (con aviso).
- Feriados nacionales: se cargan como **informativos** (verificar cada año) y el negocio puede sumar los suyos. **NEXO no determina cuándo ni cuánto corresponde pagar un feriado**: en el módulo Costos el negocio configura el multiplicador que se aplicará.
- _Pregunta:_ ¿el rubro trabaja feriados con regularidad? ¿cómo se marcan los francos compensatorios? Definir con la entrevistas.

### 6.10 Cierre de período

- Un período (semana, quincena o mes, configurable) pasa por: **Abierto → En revisión → Cerrado**.
- Para cerrar: todas las jornadas deben estar aprobadas o explícitamente excluidas, y no debe haber jornadas con falta de salida.
- Al cerrar se genera un **reporte con fecha de corte**.
- Si después aparece una corrección, el administrador **reabre** el período, y la reapertura queda registrada con motivo.

### 6.11 Qué ve el empleado de sus horas

Propuesta: el empleado ve **todas sus marcaciones y horas**, incluso las pendientes, con la etiqueta de estado. Es su comprobante y su beneficio principal.

### 6.12 Personas menores de edad y regímenes especiales **[CONSULTAR PROFESIONAL]**

En gastronomía y comercio puede haber trabajadores menores de 18 u otros regímenes con límites distintos. NEXO no los trata distinto en el MVP. **Hay que consultar a un profesional antes de tomar clientes con esa situación.**

---

### 6.13 Costo laboral estimado (módulo Costos) **[VALIDAR RR. HH.]**

Resumen de las reglas; el detalle, con ejemplos numéricos resueltos, está en `10_MODULO_COSTOS.md`.

- **Esquema de pago:** por hora, por día o mensual, con **vigencias** (cada cambio crea una versión; no se pisa el pasado).
- **Reglas de recargo que define el negocio:** nocturno, sábado, domingo, feriado, franco trabajado y **horas extra por tramos** (diarias, semanales o mensuales). Si varias aplican a la vez, el negocio elige cómo combinarlas: **el mayor**, **sumar** o **multiplicar**.
- **Adicionales y beneficios:** bonus fijo o porcentual, presentismo con condiciones, comida, viáticos, por objetivo. Los **descuentos** nunca son automáticos.
- **Ausencias:** cada una tiene categoría, **¿avisó?** y **¿justificada?**. Una **matriz propia del negocio** define si se paga, no se paga o se descuenta. Clasificar es una **decisión administrativa**, no una conclusión legal.
- **Vacaciones y francos:** saldo informativo según una tabla de días por antigüedad que carga el negocio.
- **Resultado:** costo estimado **por hora, por día, por semana y por mes**, por persona, sector y sucursal, con **cada línea explicada**.
- **Siempre «Estimación».** No es un recibo ni una liquidación.
- **Privacidad:** los encargados **no** ven tarifas por defecto; el empleado ve solo su estimación y solo si el negocio lo habilita.
- **El «plus» frente a Excel:** el costo se ve **antes de publicar el horario**, se compara lo planificado con lo real, y todo queda con historial.

## 7. Procesos de punta a punta

### 7.1 Alta de un negocio

1. El dueño crea su cuenta y acepta términos y política de privacidad.
2. Completa nombre del negocio y zona horaria (por defecto Argentina).
3. NEXO crea el espacio y lo deja como administrador.
4. Un asistente corto sugiere: cargar sucursal y sectores, sumar empleados, crear la primera semana.

### 7.2 Alta de empleado

1. El administrador entra a **Mi equipo** y crea la ficha (nombre, puesto, sector, sucursal).
2. Si la persona tiene mail o teléfono, envía invitación; si no, queda como ficha sin cuenta (el encargado puede cargar su asistencia).
3. La persona activa su cuenta con el enlace.
4. NEXO vincula la cuenta con la ficha.

**Importación:** carga masiva desde planilla CSV con vista previa de errores.

### 7.3 Planificación semanal

1. El encargado elige la semana (o copia la anterior).
2. Carga turnos por persona. NEXO impide superposiciones y avisa de ausencias/francos.
3. El administrador (o encargado habilitado) **publica**.
4. NEXO guarda la versión y avisa al equipo.

### 7.4 Día de trabajo

1. El empleado abre NEXO (muestra su próximo turno).
2. Toca **Marcar entrada**. Ve el resultado: "Entrada registrada a las 09:02" o **"No se registró"** si falló la conexión.
3. Al terminar, toca **Marcar salida**.
4. El encargado ve en su inicio las inconsistencias del día.

### 7.5 Corrección

Ver 6.5. Se notifica a quien pidió y a quien debe resolver.

### 7.6 Solicitud de ausencia o cambio

1. El empleado elige el tipo, las fechas y el motivo.
2. Se notifica al responsable.
3. El responsable aprueba o rechaza (con motivo si rechaza).
4. Se actualiza el estado y se avisa al empleado.

### 7.7 Cierre de período

Ver 6.10.

### 7.8 Baja de un empleado

1. El administrador **desactiva** a la persona.
2. Pierde el acceso a ese negocio. Su historial queda intacto y visible para quienes corresponda.
3. Si vuelve, se **reactiva** la misma ficha (sin duplicar historial).

### 7.9 Costos: del horario al costo del mes

1. El administrador carga **cómo se paga** a cada persona (hora, día o mes) y las **reglas** de su negocio.
2. Al armar la semana ve el **costo proyectado** y el desvío frente al presupuesto.
3. Durante el mes, las marcaciones y las ausencias clasificadas actualizan el **costo real**.
4. Los turnos sin marcación aparecen en **«Ausencias por clasificar»** para que el encargado indique si avisó y si fue justificada.
5. Al cerrar el período, el costo se **congela** y se puede exportar un reporte para el contador.
6. Si el negocio lo habilita, cada empleado ve **su estimación del mes**.

### 7.10 Pedir ayuda a NEXO Acompaña

Etapa inicial (manual): botón "Necesito ayuda" que abre un formulario/mail; el equipo responde y coordina fuera de la app. Etapa 2: se gestiona dentro de NEXO con permisos acotados y revocables.

---

## 8. Experiencia de uso (resumen)

### Principios

1. Pensado primero para el **celular del empleado**.
2. El administrador puede **consultar y aprobar todo desde el celular**; armar la grilla de turnos es más cómodo en pantalla grande pero también funciona en móvil (vista por día).
3. Estados siempre con texto e ícono.
4. Confirmación antes de publicar o aprobar.
5. Mensajes claros, en voseo, sin tecnicismos.
6. El peor error posible es que el empleado crea que marcó y no. Por eso el resultado de marcar es siempre explícito.

### Pantallas — administrador / encargado

Inicio (personal activo, turnos de hoy, pendientes, inconsistencias) · Mi equipo · Calendario de horarios (**con costo en vivo** desde C2) · Publicaciones · Asistencia (marcaciones, inconsistencias, correcciones, **ausencias por clasificar**) · Solicitudes · Reportes · Cierre de período · **Costos** (panel, costo por persona, reportes, presupuestos) · Notificaciones · Configuración (negocio, sucursales, sectores, puestos, usuarios, plan, **reglas de costos**).

### Pantallas — empleado

Inicio (próximo turno, botón de marcar, estado de la jornada) · Mis horarios · Horario del equipo · Mis marcaciones y horas · **Mi estimación del mes (si el negocio la habilita)** · Mis solicitudes · Notificaciones · Mi perfil.

### Estados vacíos

Todas las pantallas tienen un mensaje útil cuando no hay datos, con un botón para la primera acción.

---

## 9. Notificaciones

| Evento                                                  | Quién recibe          | Canal MVP                  |
| ------------------------------------------------------- | --------------------- | -------------------------- |
| Cronograma publicado                                    | Empleados del período | App + email                |
| Turno modificado después de publicar                    | Persona afectada      | App + email                |
| Nueva solicitud / corrección                            | Responsable           | App (+ email configurable) |
| Solicitud resuelta                                      | Quien la creó         | App + email                |
| Falta salida                                            | Encargado             | App                        |
| Ausencias por clasificar                                | Encargado             | App                        |
| Presupuesto o tope de horas extra superado (proyección) | Administrador         | App + email                |
| Invitación                                              | Invitado              | Email                      |

WhatsApp no entra en el MVP (costos y plantillas aprobadas). Se evalúa tras validar con clientes. Las notificaciones **nunca reemplazan** el estado oficial dentro de la app.

---

## 10. NEXO Acompaña (servicio profesional)

Línea de servicios adicional a la suscripción. El software ordena la información; el servicio ayuda a interpretarla y llevarla a la práctica.

### Catálogo inicial

| Servicio                      | Entregable                    | Límite                               |
| ----------------------------- | ----------------------------- | ------------------------------------ |
| Organización de horarios      | Cronograma propuesto          | El empleador valida y publica        |
| Administración de información | Fichas y datos ordenados      | Solo datos autorizados               |
| Revisión de novedades         | Listado de inconsistencias    | No certifica hechos no comprobados   |
| Preparación de reportes       | Informe de horas y pendientes | No es liquidación legal              |
| Diseño de encuestas           | Cuestionario y plan de envío  | Informar finalidad y anonimato       |
| Análisis de clima             | Informe agregado              | Sin divulgar respuestas individuales |
| Mejora de procesos            | Diagnóstico y propuesta       | No sustituye asesoría legal          |
| Capacitación                  | Sesión para administradores   | Alcance definido                     |

### Lo que requiere profesionales habilitados

Asesoramiento jurídico laboral, liquidación definitiva de haberes, certificaciones, trámites oficiales, interpretaciones normativas con impacto jurídico. NEXO Acompaña no los ofrece salvo que haya profesionales habilitados que los presten en forma expresa.

### Cómo se comunica

"Asistencia organizacional y administrativa en RR. HH." **No** "departamento de RR. HH. tercerizado".

### Formatos

Asistencia puntual · Acompañamiento mensual (bolsa de horas) · Consultoría organizacional. Cada uno detalla horas, tiempos de respuesta, entregables, exclusiones y tratamiento de información.

### Reglas

- El cliente sigue siendo responsable de sus obligaciones como empleador.
- El acceso del profesional a la información es explícito, acotado y revocable.
- Se mide el tiempo para que ningún paquete se vuelva ilimitado.
- **Postura con otros profesionales de RR. HH.:** pueden ser aliados que recomienden NEXO. Definir antes si se les deriva trabajo o si pueden prestar servicios dentro de NEXO (ver documento interno).

---

## 11. Modelo de negocio

### Tres líneas de ingreso

1. **Suscripción mensual por negocio** (según cantidad de empleados activos y módulos).
2. **Implementación inicial** (alta, importación de empleados, configuración, capacitación), cobrada una vez cuando requiere trabajo.
3. **NEXO Acompaña** (servicios cotizados aparte).

### Estructura de planes (hipótesis para probar)

| Plan    | Para quién                       | Empleados activos (referencia) |
| ------- | -------------------------------- | ------------------------------ |
| Inicial | Negocio chico                    | hasta 10                       |
| Equipo  | Más operación                    | 11 a 25                        |
| Gestión | Más complejidad / varios locales | 26 a 50                        |

Los límites y precios se fijan con costos reales y entrevistas. **No se publica ningún precio hasta tener esos números.** Las cifras de referencia anteriores no incluyen administradores ni encargados que no marquen asistencia; definir esa regla antes de cobrar.

### Principios de precio

- Cobro mensual por negocio, simple y anticipable.
- Nada de cobrar por cada marcación.
- Precio y condiciones claros antes de activar.
- Decidir **moneda de cobro y regla de ajuste** (en Argentina es una decisión de negocio, no un detalle).
- Cancelación clara y **exportación de datos** al irse.

### Cómo probar el precio

En los primeros pilotos probar tres ofertas: solo suscripción · suscripción + implementación acompañada · suscripción + paquete mensual de NEXO Acompaña. Registrar qué eligen, qué objeciones aparecen y qué funciones usan de verdad.

---

## 12. Métricas

### Métrica principal

**Negocios que, en una semana, publican un cronograma, tienen marcaciones de al menos el 70 % de su equipo activo y resuelven las solicitudes pendientes dentro de NEXO.** (Umbral de partida; ajustar con el piloto.)

### Otras métricas

- **Activación:** negocios registrados · con 5+ empleados cargados · con primer cronograma publicado · con primera asistencia · días hasta la primera semana operativa.
- **Adopción del empleado:** % del equipo activo que usó NEXO en la semana (la métrica más predictiva).
- **Calidad:** % de jornadas completas · % de correcciones · conflictos detectados · tiempo medio de resolución de solicitudes.
- **Retención:** clientes activos al cierre de mes · cancelaciones y su motivo.
- **Negocio:** ingreso mensual recurrente · ingreso promedio por negocio · costo de adquisición · margen · horas de NEXO Acompaña por cliente.
- **Cualitativas:** cuántas veces el cliente vuelve a WhatsApp o papel · tareas que completa sin ayuda · satisfacción.

No decidir por una sola métrica: más marcaciones puede significar más adopción o más errores.

---

## 13. Qué se promete y qué no

**Se puede decir:** ordena horarios, asistencia y solicitudes; **estima el costo de tu equipo con las reglas que cargás vos, por hora, día y mes, y lo muestra antes de publicar el horario**; deja un historial claro de cambios; se usa desde el celular; mantiene los datos de cada negocio separados.

**No se puede decir:** que cumple la ley laboral automáticamente, que liquida sueldos o emite recibos, que «calcula el sueldo», que determina qué corresponde pagar, que reemplaza a un contador o abogado, que sirve como prueba legal garantizada, ni nombrar funciones que todavía no existen como si estuvieran disponibles.

---

## 14. Glosario

| Término                    | Significado                                                                                  |
| -------------------------- | -------------------------------------------------------------------------------------------- |
| Administrador              | Usuario con control principal del negocio en NEXO                                            |
| Encargado                  | Usuario que gestiona la operación de los sectores que se le asignan                          |
| Empleado                   | Persona con ficha en un negocio                                                              |
| Ficha                      | Registro de una persona en el negocio (puede no tener cuenta)                                |
| Turno                      | Período de trabajo planificado                                                               |
| Publicación                | Versión oficial de un cronograma, con aviso al equipo                                        |
| Marcación                  | Evento de entrada o salida                                                                   |
| Jornada                    | Par entrada → salida de una persona                                                          |
| Corrección                 | Ajuste vinculado a un registro original, con motivo y responsable                            |
| Carga manual               | Marcación cargada por un responsable, con motivo                                             |
| Franco                     | Día libre programado                                                                         |
| Licencia / Ausencia        | Día(s) sin trabajar informados o aprobados                                                   |
| Bloque                     | Franco, ausencia o vacaciones mostrados en el calendario                                     |
| Período                    | Rango de fechas (semana, quincena, mes) para revisar y cerrar                                |
| Cierre de período          | Estado en el que el período queda revisado y congelado                                       |
| Estimación (Costos)        | Cálculo de gestión del costo laboral con las reglas del negocio; no es liquidación ni recibo |
| Esquema de pago            | Cómo se paga a una persona (hora, día o mes) con vigencia                                    |
| Regla de pago              | Condición y multiplicador definidos por el negocio (nocturno, domingo, feriado, extra)       |
| Hora extra                 | Horas por encima de un umbral que define el negocio, con tramos                              |
| Política de combinación    | Cómo se combinan varias reglas sobre el mismo tramo: el mayor, sumar o multiplicar           |
| Costo efectivo por hora    | Costo total de la persona dividido las horas trabajadas                                      |
| Presentismo                | Adicional condicionado a no tener faltas injustificadas (configurable)                       |
| Plantilla de reglas        | Conjunto opcional de reglas revisado por un profesional, copiable y editable                 |
| NEXO Acompaña              | Servicio profesional de asistencia de RR. HH.                                                |
| Piloto                     | Prueba guiada con un negocio                                                                 |
| Sucursal / Sector / Puesto | Local / área de trabajo / función                                                            |
| PWA                        | Web instalable en el celular como una app                                                    |
| Multiempresa               | Muchos negocios en la misma plataforma, cada uno con sus datos separados                     |
