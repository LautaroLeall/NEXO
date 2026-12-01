# NEXO — Documento interno de gestión (para nosotros)

**Versión 2.2 · 28 de noviembre de 2026**

**Para:** Lautaro (desarrollo) y su hermana (RR. HH., ventas, servicio).

**Uso:** documento de trabajo de los dos. No se comparte con clientes.

---

## 1. Resumen en una página

**Qué construimos:** NEXO, una web para el celular que ordena turnos, asistencia y solicitudes de negocios de 5 a 35 personas **y estima cuánto cuesta cada persona, turno, día y mes** (módulo **Costos**, ver `10_MODULO_COSTOS.md`). Más NEXO Acompaña, un servicio de ayuda de RR. HH.

**Quiénes somos:** dos personas con perfiles complementarios. Lautaro construye el producto; su hermana (estudiante de Lic. en RR. HH.) conoce el dominio, valida las reglas, vende y presta el servicio.

**Hipótesis a probar:** los negocios chicos con turnos pagarán una suscripción simple por reemplazar WhatsApp y planillas, **y el costo laboral en vivo es el motivo que los hace dejar Excel**; una parte contratará ayuda humana.

**Cómo reducimos riesgo:** no construimos todo. Primero entrevistamos, después hacemos un MVP en dos tramos, y lo probamos con 2 o 3 negocios.

**Qué decidimos ya:** stack (Supabase + React + TypeScript + Vercel), roles fijos (admin / encargado / empleado), alcance por tramos, y que NEXO **no** liquida sueldos, no emite recibos ni promete cumplimiento legal: **estima costos con reglas que define cada negocio**, sin distinguir ni registrar la situación registral de nadie.

**Qué falta lo más importante:** (1) hablar con 10 a 15 negocios, (2) revisar con un profesional lo legal y laboral, (3) investigar competencia, (4) definir precio con números reales, (5) verificar que el nombre esté disponible.

---

## 2. Reparto de responsabilidades

| Área                             | Lautaro                                 | Hermana                                                                          |
| -------------------------------- | --------------------------------------- | -------------------------------------------------------------------------------- |
| Producto y reglas de dominio     | Traduce a requisitos, datos y pantallas | **Define y valida** jornada, francos, licencias, estados, categorías de ausencia |
| Entrevistas y elección de rubro  | Prepara el prototipo, escucha           | **Lidera**                                                                       |
| Arquitectura, seguridad, calidad | **Todo**                                | Revisa riesgos de privacidad desde lo organizacional                             |
| Legal y laboral                  | Implementa lo que se decida             | **Arma el pedido** a abogado/contador y gestiona la revisión                     |
| Ventas y pilotos                 | Demo y soporte técnico                  | **Lidera** contacto, propuesta, cierre                                           |
| NEXO Acompaña                    | Soporte técnico                         | **Diseña y presta** (arranca manual)                                             |
| Precios y economía               | Aporta costos técnicos                  | **Lidera**; números cargados por los dos                                         |
| Soporte al cliente               | Segundo nivel (bugs)                    | Primer nivel (uso, capacitación)                                                 |
| Marca y comunicación             | Aplica el manual en la app              | Aplica el manual en material comercial                                           |
| Finanzas y administración        | Compartido                              | Compartido                                                                       |

**Regla de trabajo:** decisiones de producto con impacto en cómo trabaja un negocio las propone ella; las de arquitectura y seguridad, él. Si hay desacuerdo, se registra en el registro de decisiones y se prueba con un cliente.

### Ritmo de trabajo sugerido

- **Lunes (30 min):** prioridades de la semana, bloqueos.
- **Viernes (30 min):** qué se hizo, aprendizajes de entrevistas/pilotos, actualizar el tablero.
- **Registro de decisiones:** al tomar cada decisión, cargarla (plantilla en la sección 5).
- **Una sola fuente de verdad:** este paquete de documentos en el repositorio; los demás chats y notas se pasan acá.

---

## 3. Contradicciones de la documentación original: cómo quedaron resueltas

| #   | Tema                                                                                     | Resolución adoptada                                                                                                   |
| --- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| 1   | Rol Encargado                                                                            | **Entra en el MVP.** Tres roles fijos con permisos sembrados                                                          |
| 2   | Notificaciones                                                                           | **Básicas en Tramo A** (in-app + email de publicación); completas en Tramo B                                          |
| 3   | Exportación                                                                              | **Tramo B** (CSV). Se corrige el backlog para que coincida con el roadmap                                             |
| 4   | Vacaciones                                                                               | Tipo de solicitud **sin saldos ni cálculo**; genera bloque en calendario                                              |
| 5   | Marcación olvidada                                                                       | La corrección tipo "agregar marcación" **no requiere evento original**                                                |
| 6   | Usuario ↔ empleado                                                                       | Un usuario puede tener **varias fichas** (una por negocio)                                                            |
| 7   | Modelado de turnos                                                                       | Fecha local + hora local + `starts_at/ends_at` derivados con la zona del negocio                                      |
| 8   | Documentos del empleado                                                                  | **Fuera del MVP.** Se quita la mención                                                                                |
| 9   | Cantidad de pilotos                                                                      | **2 a 3 negocios** del mismo rubro                                                                                    |
| 10  | Admin en celular                                                                         | Consultar y aprobar funciona perfecto en celular; armar grilla se optimiza en pantalla grande                         |
| 11  | Estados de asistencia                                                                    | En curso · Falta salida · Pendiente · Aprobada. Sin "revisada"                                                        |
| 12  | Nombres de archivo                                                                       | Paquete renumerado (este)                                                                                             |
| 13  | Alcance repetido en 5 docs                                                               | **Un solo alcance canónico** (sección 4 de este documento)                                                            |
| 14  | «Preliquidación estimativa» (esqueleto de una línea) vs. necesidad real de costo laboral | **Reemplazada por el módulo Costos** (doc 10), con reglas configurables, explicación línea por línea y tramos propios |
| 15  | «NEXO no calcula pagos por feriado» vs. necesidad de recargos                            | NEXO **no determina** qué corresponde pagar; el negocio configura multiplicadores y el motor los aplica               |
| 16  | Vacaciones «sin saldos» (DEC-003) vs. necesidad de control                               | **Saldos informativos** con tabla de días que carga el negocio (DEC-026)                                              |

---

## 4. Alcance canónico del MVP

> Esta es la **única** lista de alcance. Los demás documentos la enlazan.

### Tramo A — MVP demostrable (≈ 88 días de desarrollo; 71 son imprescindibles — ver `07_BACKLOG_GENERAL.md`)

- Registro, login, recuperar contraseña, aceptación de términos.
- Crear negocio, sucursales, sectores, puestos.
- Equipo: alta, edición, desactivación, invitaciones, importación CSV.
- Roles: administrador, encargado (con alcance), empleado.
- Horarios: calendario semanal, turnos, copiar semana, bloqueo de superposición, cruce de medianoche, publicación con versión, "visto" del empleado.
- Vista del empleado: próximo turno, horario propio y del equipo.
- Asistencia: marcar entrada/salida desde el celular, hora del servidor, idempotencia, carga manual con motivo, solicitud y aprobación de correcciones, jornadas y estados.
- Auditoría de acciones relevantes y pantalla de historial.
- Notificaciones: campana en la app y email de publicación y modificación.

### Tramo B — MVP completo para piloto pago (≈ 35 días más)

- Solicitudes: cambio de turno, ausencia, franco, vacaciones, marcación olvidada.
- Bloques de franco/ausencia/vacaciones en el calendario.
- Reportes: horas planificadas vs. registradas, pendientes, inconsistencias.
- Exportación CSV.
- Cierre y reapertura de período.
- Notificaciones completas con preferencias.
- Plan y límites de empleados (entitlements).
- PWA instalable.

### Módulo Costos (después del Tramo A; especificación en `10_MODULO_COSTOS.md`)

**Orden de entrega: Tramo A → C1 → resto del Tramo B → C2 → C3.**

| Tramo                                 | Contenido                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Esfuerzo (con detalle en `07`)  |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| **C1 Costos esenciales**              | Esquema de pago (hora / día / mes) con vigencias · reglas de recargo (nocturno, sábado, domingo, feriado, franco trabajado) y horas extra por tramos · adicionales, beneficios y descuentos · política de ausencias (avisó / justificada) y bandeja para clasificarlas · vacaciones y francos con saldo informativo · motor de cálculo con explicación línea por línea · costo por persona, hora, día y mes · reportes y CSV · «Mi estimación» del empleado | ≈ 80 d (66,5 d imprescindibles) |
| **C2 Costos que hacen la diferencia** | **Costo en vivo en el calendario** · simulador y escenarios · presupuestos y alertas · panel con tendencias · planificado vs. real en plata · actualización masiva de tarifas · congelado al cerrar el período · plantillas de reglas revisadas                                                                                                                                                                                                             | ≈ 42 d                          |
| **C3 Gestión avanzada**               | Ventas y costo laboral sobre ventas · dotación objetivo · rotación                                                                                                                                                                                                                                                                                                                                                                                          | ≈ 15 d                          |

### Etapa 2 (solo si hay demanda y revisión profesional)

Adelantos (se integran a Costos como descuento configurable) · encuestas de clima · acceso de profesionales externos · NEXO Acompaña dentro de la app · modo kiosco · alertas informativas.

### Fuera del alcance por ahora

Liquidación definitiva, recibos de sueldo y cálculo oficial de aportes/retenciones · integración con ARCA · biometría · GPS obligatorio · offline de marcaciones · app nativa · reglas por convenio · WhatsApp · cobro automático.

### Criterio de salida del MVP

Un negocio puede, durante una semana completa: planificar, publicar, ver los turnos en el celular del equipo, registrar asistencia, resolver correcciones y solicitudes, y revisar horas **sin usar otro canal como fuente oficial**.

---

## 5. Registro de decisiones

### Plantilla

```text
ID: DEC-XXX
Fecha:
Tema:
Contexto:
Opciones:
Decisión:
Motivo:
Impacto producto / técnico:
Responsable:
Fecha límite:
Estado: propuesta / aprobada / reemplazada
```

### Decisiones tomadas (propuestas para ratificar entre los dos)

| ID      | Tema                                  | Decisión                                               | Estado      |
| ------- | ------------------------------------- | ------------------------------------------------------ | ----------- |
| DEC-001 | Rol Encargado                         | Sí en MVP, 3 roles fijos                               | Propuesta   |
| DEC-002 | Notificaciones                        | In-app + email (Resend). WhatsApp después              | Propuesta   |
| DEC-003 | Vacaciones                            | ~~Solicitud sin saldos~~ — **reemplazada por DEC-026** | Reemplazada |
| DEC-004 | Horas pendientes visibles al empleado | Sí, como comprobante                                   | Propuesta   |
| DEC-005 | Dispositivo compartido                | Fuera del MVP; modelo preparado                        | Propuesta   |
| DEC-006 | Stack                                 | Supabase + React/TS + Vite + Vercel                    | Propuesta   |
| DEC-007 | Primer rubro                          | Gastronomía, a confirmar con entrevistas               | Propuesta   |
| DEC-008 | Piloto                                | 2 a 3 negocios, criterio de éxito por escrito          | Propuesta   |
| DEC-009 | Alcance                               | MVP en dos tramos (A y B)                              | Propuesta   |

### Decisiones del módulo Costos (propuestas para ratificar)

| ID      | Tema                              | Decisión                                                                                                                                                                                  | Estado    |
| ------- | --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------- |
| DEC-021 | Costos                            | Módulo central del producto (Tramos C1 a C3)                                                                                                                                              | Propuesta |
| DEC-022 | Neutralidad                       | Motor neutro y configurable. **NEXO no pregunta ni registra la situación registral.** No existe «modo sin reglas» ni «modo con leyes». Plantillas opcionales revisadas por un profesional | Propuesta |
| DEC-023 | Motor                             | TypeScript puro, compartido servidor/navegador, con casos dorados                                                                                                                         | Propuesta |
| DEC-024 | Combinación de recargos           | Por defecto «el mayor aplicable» [VALIDAR RR. HH.]                                                                                                                                        | Propuesta |
| DEC-025 | Visibilidad                       | Encargados: `none`; empleados: `off` (el dueño decide)                                                                                                                                    | Propuesta |
| DEC-026 | Vacaciones                        | Saldos informativos con tabla del negocio (reemplaza DEC-003)                                                                                                                             | Propuesta |
| DEC-027 | Tolerancia                        | Solo para indicadores y condiciones de adicionales; no altera horas                                                                                                                       | Propuesta |
| DEC-028 | Orden                             | A → C1 → B → C2 → C3                                                                                                                                                                      | Propuesta |
| DEC-029 | Moneda y redondeo                 | ARS por defecto, 2 decimales, redondeo por línea                                                                                                                                          | Propuesta |
| DEC-030 | Provisiones y costo del empleador | Porcentajes configurables **sin valores legales por defecto**                                                                                                                             | Propuesta |

### Decisiones abiertas (bloquean o condicionan)

| ID      | Tema                                                                                                       | Quién                 | Fecha límite sugerida               |
| ------- | ---------------------------------------------------------------------------------------------------------- | --------------------- | ----------------------------------- |
| DEC-010 | Nombre definitivo y marca (búsqueda INPI)                                                                  | Los dos               | Antes de comprar dominio            |
| DEC-011 | Retención de registros de asistencia                                                                       | Hermana + profesional | Antes del piloto con datos reales   |
| DEC-012 | MFA obligatorio para administradores                                                                       | Lautaro               | Antes de clientes pagos             |
| DEC-013 | Precio, moneda de cobro y ajuste                                                                           | Hermana + Lautaro     | Antes de ofrecer plan pago          |
| DEC-014 | Piloto gratis, bonificado o pago                                                                           | Hermana               | Antes del primer contacto de piloto |
| DEC-015 | Facturación y condición fiscal                                                                             | Los dos + contador    | Antes del primer cobro              |
| DEC-016 | Política con otros profesionales de RR. HH. (derivar / comisionar / permitir que presten servicio)         | Hermana               | Antes de buscar aliados             |
| DEC-017 | Qué servicios de NEXO Acompaña puede prestar legítimamente ella hoy (según su formación)                   | Hermana               | Antes de ofrecerlo                  |
| DEC-018 | Regla de "usuario" para el cobro (¿cuentan encargados/admins que no marcan?)                               | Los dos               | Con DEC-013                         |
| DEC-019 | Tolerancias y reglas de cómputo de horas (si el rubro las usa)                                             | Hermana + profesional | Tras entrevistas                    |
| DEC-020 | Región de datos y proveedores (transferencia internacional)                                                | Lautaro + profesional | Antes de producción                 |
| DEC-031 | Qué conceptos de pago usa realmente el rubro elegido (extras, nocturno, adicionales, propinas, comisiones) | Hermana               | Antes de programar C1               |
| DEC-032 | Divisores habituales (horas por mes, días por mes) y política de combinación                               | Hermana + contador    | Antes de programar el motor         |
| DEC-033 | Tabla de vacaciones por antigüedad y categorías de ausencia reales                                         | Hermana + profesional | Antes de C1-c                       |
| DEC-034 | Qué ve el empleado de su estimación (nivel) y cómo se le informa                                           | Hermana + profesional | Antes del piloto con Costos         |
| DEC-035 | Dedicación real de Lautaro y qué palancas de `07` se aplican                                               | Los dos               | Antes de comprometer fechas         |

---

## 6. Plan de trabajo (≈ 6 meses hasta tener un piloto pago)

> Los plazos dependen de la dedicación de Lautaro. Con **dedicación completa** (5 días por semana) y 25 % de colchón, el Tramo A imprescindible lleva **unas 18 semanas** y el Tramo B **unas 9 más**. A **media jornada** (2,5 días por semana) el calendario se duplica. Por eso el primer piloto se arma con la parte imprescindible del Tramo A y se va ampliando. **Ratificar entre los dos la dedicación real** antes de comprometer fechas con clientes.

### Semanas 1 a 2 — Descubrimiento y bases

| Quién   | Tareas                                                                                                                                                                                                              |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hermana | Lista de 30 negocios del rubro candidato; coordinar 10 a 15 entrevistas; preparar el guion (sección 7)                                                                                                              |
| Lautaro | Prototipo navegable de 5 pantallas (login, inicio admin, calendario semanal, marcación del empleado, asistencia/corrección); repositorio, CI y entornos (BE-001 a BE-005); investigación de competencia (sección 9) |
| Los dos | Ratificar DEC-001 a DEC-009; verificar nombre/marca; abrir la consulta con abogado/contador (sección 11)                                                                                                            |

**Salida:** 10 entrevistas hechas, rubro elegido por puntaje, prototipo mostrado a 3 a 5 personas.

### Semanas 3 a 20 — Tramo A (parte imprescindible)

| Quién   | Tareas                                                                                                                                                                           |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lautaro | Desarrollo por feature, de punta a punta, en este orden: acceso y negocio → equipo → horarios y publicación → asistencia y correcciones → inicio y avisos (backlogs `08` y `09`) |
| Hermana | Validar reglas de dominio con lo aprendido; reclutar 2 a 3 negocios piloto; redactar condiciones del piloto y el material de capacitación para empleados; avanzar legal          |
| Los dos | Revisión semanal; **demo real a un negocio amigo en cuanto estén horarios + publicación + vista del empleado + marcación** (aprox. mitad del tramo)                              |

**Salida:** versión funcionando en staging, 2 a 3 negocios piloto comprometidos por escrito, documentos legales listos.

### Semanas 21 a 24 — Piloto

| Quién   | Tareas                                                                                                     |
| ------- | ---------------------------------------------------------------------------------------------------------- |
| Hermana | Acompañar a los pilotos (alta, capacitación a empleados, soporte de primer nivel); registrar observaciones |
| Lautaro | Corregir lo que traba el uso; backups y simulacro de restauración (BE-903); revisión de seguridad (BE-905) |
| Los dos | Reunión de cierre con cada negocio; medir; decidir precio con datos                                        |

### Semanas 21 a 24 (en paralelo): «Costos concierge»

Durante el piloto, **la Lic. en RR. HH. arma a mano el costo del mes** de cada negocio con una planilla guiada y las reglas de ese negocio (tarifas, recargos, extras, ausencias). Sirve para:

- Validar que los negocios **cargarían tarifas reales** y consultarían el costo todas las semanas.
- Descubrir los **conceptos de pago reales** del rubro (insumo de DEC-031 a DEC-033).
- Probar qué **reportes** valora el dueño y el contador.

**Criterio:** si al menos 2 de 3 pilotos piden repetirlo el mes siguiente y aceptan cargar tarifas, se arranca C1.

### Después del piloto: C1, Tramo B y C2 (calendario realista)

Con **dedicación completa** de Lautaro y 25 % de colchón:

| Etapa                                                  | Duración aprox. | Acumulado desde el inicio |
| ------------------------------------------------------ | --------------: | ------------------------: |
| Descubrimiento + Tramo A imprescindible + piloto       |      24 semanas |                 semana 24 |
| **C1 imprescindible**                                  |    ≈ 17 semanas |               ≈ semana 41 |
| Resto del Tramo B (solicitudes, reportes, cierre, PWA) |     ≈ 9 semanas |               ≈ semana 50 |
| **C2**                                                 |    ≈ 11 semanas |               ≈ semana 61 |
| C3                                                     |     ≈ 4 semanas |               ≈ semana 65 |

> **Advertencia de calendario.** Con una sola persona programando y toda la especificación, el producto completo lleva **más de un año**. A media jornada, el doble. Opciones para acortar, **a decidir entre los dos (DEC-035):** (1) aplicar las palancas de `07`; (2) vender el piloto con asistencia + **Costos concierge** y financiar el desarrollo de C1; (3) sumar a un segundo desarrollador o freelance para el motor y las pruebas; (4) recortar C1 a una versión mínima (tarifa × horas + recargos + vista mensual) y ampliar con lo que pidan los clientes.

### Hitos de control (decisión "seguimos / ajustamos / frenamos")

| Hito              | Pregunta                                                                       |
| ----------------- | ------------------------------------------------------------------------------ |
| Fin semana 2      | ¿El problema es real y frecuente? ¿Cuántos entrevistados aceptan un piloto?    |
| Mitad del Tramo A | ¿La demo real genera interés? ¿Los empleados entienden la marcación sin ayuda? |
| Fin del piloto    | ¿Alguien pagaría? ¿Cuánto y qué pidió que no teníamos?                         |

**Criterios numéricos de partida (ajustar entre los dos):**

- De 10 a 15 entrevistas, al menos **5** dicen que el problema les duele **y** que probarían.
- De los pilotos, al menos **2** de 3 completan una semana completa en NEXO.
- Al menos **1** acepta pagar un precio concreto o firmar una carta de intención.

---

## 7. Guía para entrevistas (a cargo de la Lic. en RR. HH.)

**Regla:** los primeros 10 minutos **no se muestra el producto**. Se entiende el proceso actual.

### Guion

1. ¿Cómo organizan hoy los horarios? ¿Quién los arma y con cuánta anticipación?
2. ¿Cómo comunican los cambios?
3. ¿Cómo registran entrada y salida?
4. ¿Qué pasa cuando alguien falta o llega tarde?
5. ¿Cómo juntan las horas a fin de mes? ¿Cuánto tiempo les lleva?
6. ¿Qué errores o discusiones aparecen más seguido?
7. ¿Probaron alguna herramienta antes? ¿Por qué la dejaron?
8. ¿Cuánto tiempo administrativo les lleva por semana?
9. ¿Quién tendría que aprobar una compra?
10. Si resolviera esto, ¿qué resultado justificaría pagarlo?
11. ¿Tienen empleados menores de 18? ¿Trabajan feriados? ¿Hacen turno cortado? ¿Usan tolerancias?
12. ¿Todos los empleados tienen celular con datos? ¿Tienen mail?
13. ¿Saben hoy cuánto les cuesta cada persona por mes? ¿Cómo lo calculan y cuánto tiempo les lleva?
14. ¿Cómo pagan: por hora, por día o mensual? ¿Cómo manejan nocturnas, fines de semana, feriados y horas extra?
15. ¿Pagan bonus, presentismo, comida, viáticos u otros adicionales? ¿Cómo los deciden?
16. ¿Qué pasa cuando alguien falta (avisó o no, justificó o no)? ¿Cómo lo registran?
17. ¿Les interesaría **ver el costo del horario antes de publicarlo**? ¿Qué decidirían distinto?
18. ¿Estarían dispuestos a cargar los importes de pago en una herramienta? ¿Quién los vería?
19. ¿Mostrarían a cada empleado una estimación de sus horas o de lo que cobra?

### Ficha de cada entrevista (para cargar en una planilla)

Negocio · rubro · cantidad de personas · quién respondió · cómo organizan hoy · dolor principal (1 a 5) · herramientas usadas · quién decide la compra · interés en piloto (sí/no/tal vez) · objeciones · frases textuales útiles · observaciones sobre el dominio (nuevas reglas, casos raros).

### Puntaje para elegir el primer rubro

Puntuar de 1 a 5 y multiplicar por el peso:

| Criterio                          | Peso |
| --------------------------------- | ---- |
| Intensidad del problema           | 3    |
| Frecuencia de uso                 | 2    |
| Voluntad y capacidad de pago      | 3    |
| Facilidad de acceso a compradores | 2    |
| Simplicidad normativa/operativa   | 2    |
| Posibilidad de referencias        | 1    |

El rubro con mayor puntaje total **y** evidencia de entrevistas es el elegido.

### Criterios de descalificación de un prospecto

Nadie tiene smartphone · el dueño no quiere registrar horas formalmente · rotación tan alta que no justifica el alta · exigen biometría o integración con nómina desde el día uno.

---

## 8. Diseño del programa piloto

| Aspecto                           | Propuesta de partida (a decidir: DEC-014)                                                                                                           |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Duración                          | 4 semanas                                                                                                                                           |
| Alcance                           | Un local, hasta 15 personas                                                                                                                         |
| Funciones                         | Horarios, asistencia, correcciones (y solicitudes si Tramo B está listo) + **Costos concierge** armado a mano por la Lic. en RR. HH.                |
| Acompañamiento                    | Reunión de arranque, capacitación a empleados, revisión a mitad y cierre                                                                            |
| Compromiso del negocio            | Usar NEXO como fuente oficial durante el piloto; designar un responsable; permitir observar; dar feedback                                           |
| Compromiso nuestro                | Soporte en horario acordado; corregir bugs críticos; no usar datos fuera del piloto; entregar un informe                                            |
| Costo                             | A decidir. Recomendación: **algo simbólico o carta de intención**, para filtrar curiosos                                                            |
| Criterio de éxito (firmado antes) | Ej.: 80 % del equipo marca en al menos 8 de 10 jornadas; el encargado cierra la semana sin planillas paralelas; el negocio dice si pagaría y cuánto |
| Datos                             | Datos reales solo con acuerdo de confidencialidad y aviso a los empleados                                                                           |
| Salida                            | Informe de uso, lista de problemas, decisión de continuar con plan pago                                                                             |

### Qué observar

Qué tareas completan solos · dónde se traban · qué información falta · cuántas veces vuelven a WhatsApp o papel · qué módulo usan todos los días · qué pagarían por conservar.

### Lo que hay que avisar a los empleados del piloto

Qué datos se registran, para qué, quién los ve, y que pueden ver **sus propias** marcaciones. Esto es obligatorio de transparencia y mejora la adopción.

---

## 9. Competencia y alternativas (a investigar)

La competencia real hoy es **WhatsApp + Excel/Google Sheets + papel**. Además hay herramientas de turnos y asistencia, algunas internacionales y algunas con presencia en Latinoamérica. Los nombres que suelen aparecer en este rubro son Deputy, 7shifts, Homebase, Connecteam, Factorial y Buk **[VERIFICAR cuáles operan en Argentina, precios actuales y funciones; este paquete no los verificó]**.

### Cómo hacer la investigación (2 a 3 horas por herramienta)

Para cada alternativa, completar:

| Campo                                          |     |
| ---------------------------------------------- | --- |
| Nombre y país                                  |     |
| Público objetivo (tamaño, rubro)               |     |
| Funciones de turnos / asistencia / solicitudes |     |
| ¿Funciona en español y en pesos?               |     |
| Precio (por empleado, por negocio) y moneda    |     |
| Prueba gratuita                                |     |
| Soporte local                                  |     |
| Lo que hace bien                               |     |
| Lo que no hace / limitaciones                  |     |
| Reseñas: quejas frecuentes                     |     |

### Preguntas que debe responder

1. ¿Qué hace NEXO que las otras no, **para un negocio argentino de 5 a 35 personas**?
2. ¿Cuál es el precio de referencia que el cliente tiene en la cabeza?
3. ¿El diferencial (software + ayuda humana de RR. HH.) es real o lo copian fácil?
4. ¿Qué haría que un cliente prefiera cambiar desde Excel/WhatsApp?

Además, para Costos: ¿la herramienta **muestra el costo del horario antes de publicarlo**? ¿Maneja **recargos y horas extra configurables**? ¿Explica cada importe? ¿Está pensada para la realidad argentina (pesos, inflación, feriados)? ¿Qué hacen con el costo de ausencias?

No comunicar ninguna ventaja como exclusiva hasta tener esta investigación.

---

## 10. Economía (planilla a completar)

### 10.1 Costos mensuales de infraestructura (completar con precios vigentes)

| Concepto             | Costo mensual | Fuente              |
| -------------------- | ------------- | ------------------- |
| Supabase (plan)      | [completar]   | [VERIFICAR precios] |
| Vercel (plan)        | [completar]   | [VERIFICAR]         |
| Resend (plan)        | [completar]   | [VERIFICAR]         |
| Dominio              | [completar]   |                     |
| Monitoreo de errores | [completar]   |                     |
| Herramientas varias  | [completar]   |                     |
| **Total fijo**       |               |                     |

### 10.2 Costos variables por negocio

Email, almacenamiento, soporte (horas), comisión de medio de pago.

### 10.3 Cálculos que tienen que salir

- Costo mensual por negocio = (costos fijos / negocios) + variables.
- Punto de equilibrio = costos fijos totales / (precio mensual − costo variable por negocio).
- Horas de soporte por negocio que el precio puede absorber.
- Cuántos negocios hacen falta para cubrir los costos de los dos (sueldo objetivo).
- Margen de NEXO Acompaña: precio por hora vs. horas reales (medirlas).

### 10.4 Reglas para el precio

1. Cobro mensual por negocio, simple.
2. Decidir moneda y ajuste (ver DEC-013).
3. Probar tres ofertas en el piloto (solo software / software + implementación / software + acompañamiento).
4. Registrar objeciones.
5. Nada de precio definitivo sin costos reales y disposición de pago comprobada.

**Costos como motor de precio.** Si Costos es el motivo de compra, es lógico que sea el **plan superior** o un módulo adicional. La tabla `business_entitlements` ya soporta claves por función (`costs.core`, `costs.live`, `costs.templates`, `costs.sales`). **No se define ningún precio sin las entrevistas y los números de la sección 10.**

> **Riesgo a vigilar:** NEXO Acompaña consume horas humanas. Si el software es barato y el servicio es el que paga, el negocio real pasa a ser una consultora. Está bien **si es una decisión consciente**.

---

## 11. Legal, privacidad y laboral: qué hay que consultar

**Importante:** nada de esto está verificado en este paquete. Lo laboral y lo de datos personales debe revisarlo un profesional matriculado antes de operar con datos reales o vender.

### 11.1 Consultas para abogado/a (datos personales y contratos)

1. ¿Qué obligaciones tenemos como proveedor que trata datos de empleados de nuestros clientes? ¿Quién es "responsable" y quién "encargado" del tratamiento?
2. ¿Debemos inscribir una base de datos ante la autoridad (AAIP)? ¿Quién la inscribe: NEXO o el cliente?
3. Redacción de: términos y condiciones, política de privacidad, contrato de tratamiento de datos con clientes, contrato de piloto, contrato de NEXO Acompaña, acuerdo de confidencialidad.
4. ¿Cómo informamos a los empleados de los clientes (aviso de privacidad)?
5. Región de datos y transferencia internacional con Supabase/Vercel/Resend.
6. Retención de registros de asistencia y conservación de backups.
7. Límites de responsabilidad de NEXO y qué decir (y no decir) en la publicidad.
8. Seguro de responsabilidad civil/profesional para NEXO Acompaña.
9. Propiedad de la marca y registro (INPI).

### 11.2 Consultas para contador/a

1. Alta fiscal para facturar el servicio (monotributo o responsable inscripto) y facturación electrónica.
2. Moneda de facturación y ajustes.
3. Qué incluir en el contrato para el cobro recurrente.

### 11.3 Consultas laborales (abogado/a laboralista)

1. ¿Qué se puede afirmar sobre el valor de un registro de asistencia en NEXO y qué no?
2. Trabajadores menores de edad y regímenes especiales: límites relevantes para el rubro elegido.
3. Convenio colectivo aplicable al rubro: qué parámetros no debemos asumir.
4. Para Costos: las consultas específicas están en `10_MODULO_COSTOS.md`, sección 14.4 (límites de la estimación, descuentos, antigüedad y vacaciones, plantillas, textos legales, menores de edad).
5. Cómo registrar "vacaciones", "licencias" y "ausencias" en el sistema sin inducir a conclusiones jurídicas.

### 11.4 Normativa a revisar (referencias oficiales a consultar)

- Ley de Contrato de Trabajo 20.744 (texto actualizado).
- Modificaciones recientes de la reforma laboral (la documentación original menciona la Ley 27.802 y el Decreto 407/2026 **[VERIFICAR existencia, texto y alcance en las fuentes oficiales]**).
- Ley 25.326 de Protección de Datos Personales y guías de la AAIP.
- ARCA: relaciones laborales y registración de trabajadores.
- Convenios colectivos del rubro elegido (consulta oficial de convenios).
- Normativa de firma electrónica y conservación de documentos, si se avanza en Etapa 2.

### 11.5 Lo que NEXO se compromete a **no hacer** (política de producto)

- No generar recibos ni documentos que aparenten validez legal.
- No presentar una estimación de costos como liquidación definitiva ni como recibo.
- No preguntar, registrar ni condicionar el producto a la situación registral de las personas; no ofrecer un «modo sin reglas».
- No facilitar la ocultación de horas ni el borrado de registros.
- No afirmar que alguien está registrado correctamente por tener ficha en NEXO.
- No calificar automáticamente una relación laboral.
- No pedir datos de salud.

### 11.6 Documentos a tener **antes** del primer cliente con datos reales

- [ ] Términos y condiciones
- [ ] Política de privacidad
- [ ] Contrato de tratamiento de datos
- [ ] Contrato/condiciones del piloto
- [ ] Aviso de privacidad para empleados
- [ ] Política de retención
- [ ] Procedimiento de incidentes de seguridad
- [ ] Contrato de NEXO Acompaña (si se ofrece)

---

## 12. NEXO Acompaña: cómo arrancar sin software

El servicio se puede validar **manualmente** desde el primer piloto.

### Primer paquete concreto (propuesta)

**"Puesta en marcha acompañada"**: alta del negocio, carga del equipo, armado de la primera semana, capacitación al administrador y a los empleados, y revisión al cierre de la primera semana.

| Elemento        | Detalle                                                           |
| --------------- | ----------------------------------------------------------------- |
| Entregables     | Equipo cargado, primera semana publicada, guía de uso de una hoja |
| Horas estimadas | A medir en el primer piloto                                       |
| Exclusiones     | Asesoramiento legal, liquidación, trámites ante organismos        |
| Precio          | A definir con horas reales                                        |

### Reglas

- Solo ofrecer lo que ella esté en condiciones de prestar (DEC-017). Describir su formación con precisión.
- Todo servicio lleva alcance, entregables, plazo, precio y exclusiones por escrito.
- Registrar el tiempo real de cada tarea.
- Confidencialidad y acuerdo de tratamiento de datos antes de acceder a información.
- Derivar a profesional habilitado lo que exceda su competencia.

### Relación con otros profesionales de RR. HH. y contadores

Son potenciales aliados que recomiendan NEXO, pero NEXO Acompaña es parcialmente competencia. Opciones (decidir en DEC-016):

1. **Derivación mutua** sin comisión.
2. **Comisión** por cliente referido.
3. **Plataforma abierta:** ellos prestan servicios dentro de NEXO (etapa posterior).

---

## 13. Estrategia comercial

### Posicionamiento

**NEXO: una forma más simple de organizar horarios, asistencia y solicitudes del equipo.** Complemento: "Y cuando necesitás más ayuda, podés sumar acompañamiento en RR. HH."

Evitar: "cumplimiento laboral automático", "liquidaciones sin errores", "100 % legal".

### A quién y por dónde

1. Dueños de negocios del rubro elegido (5 a 35 personas).
2. Encargados que recomienden al dueño.
3. Contadores y profesionales de RR. HH. que atienden varios negocios chicos.

Canales iniciales: contacto directo y visitas, referencias personales, cámaras y asociaciones de comerciantes, demo corta en el local, redes con casos reales. **Nada de campañas masivas** hasta tener 3 a 5 clientes piloto.

### Mensaje al empleado (clave para la adopción)

"Tu horario y tus horas siempre a mano, sin preguntar. Y si hay una diferencia, tenés tu comprobante."

### Proceso de venta

```mermaid
flowchart TD
    A[Prospecto] --> B[Contacto inicial]
    B --> C[Entrevista / diagnóstico]
    C --> D{Hay problema y encaje?}
    D -- No --> E[Registrar aprendizaje]
    D -- Sí --> F[Demo corta]
    F --> G[Propuesta de piloto]
    G --> H[Alta y capacitación]
    H --> I[Seguimiento de uso]
    I --> J[Plan pago / referido]
```

### Guion de primer contacto

> Hola, ¿cómo estás? Soy [nombre]. Estamos desarrollando NEXO, una herramienta para que negocios con equipos chicos organicen horarios, asistencia y pedidos de cambio desde el celular. Estamos hablando con negocios del rubro para entender cómo lo resuelven hoy y elegir algunos para probar una primera versión. ¿Podría hacerte unas preguntas sobre cómo organizan los turnos?

### Objeciones frecuentes

| Objeción                                            | Respuesta                                                                                                                                                                                            |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| "Ya usamos WhatsApp"                                | WhatsApp sirve para conversar; NEXO deja un calendario y un historial único para no tener que buscar mensajes                                                                                        |
| "Somos pocos"                                       | Por eso es simple. Evaluemos cuánto tiempo y errores tienen hoy                                                                                                                                      |
| "Mis empleados no van a querer aprender algo"       | Ven el próximo turno, marcan y piden cambios. Nada más                                                                                                                                               |
| "No tengo tiempo para configurarlo"                 | Ofrecemos puesta en marcha acompañada                                                                                                                                                                |
| "¿Me calcula los sueldos?"                          | No liquida ni emite recibos. Te muestra una **estimación del costo** de tu equipo con las reglas que cargás vos, para que decidas antes de publicar el horario. La liquidación sigue con tu contador |
| "¿Cuánto me cuesta cada empleado?"                  | Lo ves por hora, por día y por mes, con cada importe explicado (horas, tarifa, regla). Es una estimación de gestión                                                                                  |
| "No quiero cargar los sueldos"                      | Es tu decisión y vos controlás quién ve qué. Podés empezar solo con horas y sumar los importes después                                                                                               |
| "¿Mis empleados van a ver lo que cobran los demás?" | No. Cada persona ve solo lo suyo y solo si vos lo habilitás                                                                                                                                          |
| "¿Sirve para cualquier convenio?"                   | Cada negocio configura sus reglas; hay plantillas opcionales revisadas por profesionales. Lo que corresponde pagar lo define tu contador                                                             |
| "¿Sirve como registro legal?"                       | Ordena registros con historial; qué valor tienen ante un reclamo lo debe evaluar su contador o abogado                                                                                               |
| "Siento que es para vigilar"                        | Es para que todos vean lo mismo. El empleado también ve sus horas                                                                                                                                    |
| "Mis empleados no tienen datos"                     | Se evalúa carga por el encargado; el modo kiosco llegará más adelante                                                                                                                                |
| "Excel es gratis"                                   | Es cierto. El costo está en tiempo y en errores; probemos una semana                                                                                                                                 |
| "Es caro"                                           | Comparar con las horas semanales que hoy pierde el encargado                                                                                                                                         |

### Material comercial a producir

Landing con formulario · video demo de 60 a 90 segundos (con la app real) · PDF corto · PDF largo · planes y límites (cuando haya precio) · preguntas frecuentes · condiciones del piloto · política de privacidad · caso de éxito autorizado.

### Reglas de la demo

Mostrar: calendario, crear turno, publicar, vista del empleado, marcar, enviar solicitud, resolverla, reporte. **No mostrar lo que no existe.**

---

## 14. Métricas y metas del piloto (propuesta)

| Métrica                          | Definición                                                                            | Meta piloto                              |
| -------------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------- |
| Activación                       | Negocio con 5+ empleados, primer cronograma publicado y primera marcación en ≤ 7 días | 100 % de pilotos                         |
| Adopción del empleado            | % del equipo activo que usó NEXO en la semana                                         | ≥ 70 %                                   |
| Semana completa                  | Planificó, publicó, hubo marcaciones del equipo y resolvió pendientes en NEXO         | ≥ 2 de 3 pilotos                         |
| Jornadas completas               | % de jornadas con entrada y salida                                                    | ≥ 90 %                                   |
| Resolución                       | Tiempo medio de solicitudes                                                           | < 24 h                                   |
| Vuelta a WhatsApp/papel          | Veces por semana (observación)                                                        | Tendencia a la baja                      |
| Interés de pago                  | Pilotos que aceptan pagar                                                             | ≥ 1                                      |
| **Costos: cobertura de tarifas** | % de personas con tarifa cargada (cuando Costos esté activo)                          | ≥ 80 %                                   |
| **Costos: uso semanal**          | Negocios que consultan costos al menos una vez por semana                             | ≥ 2 de 3                                 |
| **Costos: reemplazo de Excel**   | Negocios que dejaron su planilla de costos                                            | ≥ 1                                      |
| **Costos: valor percibido**      | «¿Qué decidiste distinto gracias al costo?» (entrevista)                              | Al menos 1 decisión concreta por negocio |

Revisión mensual: nuevos negocios, negocios activos, retención, calidad y seguridad, funciones más usadas, soporte, ingresos y costos, aprendizajes.

---

## 15. Registro de riesgos

Probabilidad (P) e impacto (I) de 1 a 5. Revisar al terminar cada hito.

| #   | Riesgo                                                      | P   | I   | Mitigación                                                              | Dueño   |
| --- | ----------------------------------------------------------- | --- | --- | ----------------------------------------------------------------------- | ------- |
| R1  | Construir demasiado antes de validar                        | 4   | 5   | MVP en tramos, entrevistas primero                                      | Los dos |
| R2  | Rubro demasiado amplio                                      | 3   | 4   | Elegir uno por puntaje                                                  | Hermana |
| R3  | Nadie quiere pagar                                          | 3   | 5   | Piloto con compromiso, probar precio temprano                           | Hermana |
| R4  | Competencia ya resuelve (precio/funciones)                  | 3   | 4   | Investigar antes de fijar precio y mensaje                              | Hermana |
| R5  | Fuga de datos entre negocios                                | 2   | 5   | RLS, tests en CI, revisión                                              | Lautaro |
| R6  | Reglas laborales mal aplicadas                              | 2   | 5   | No automatizar, revisión profesional                                    | Hermana |
| R7  | La estimación de Costos se toma como liquidación definitiva | 3   | 5   | Rótulo «Estimación» permanente, sin recibos (ver R21)                   | Los dos |
| R8  | Empleados no adoptan                                        | 4   | 4   | UX móvil, capacitación, beneficio claro                                 | Hermana |
| R9  | Datos sensibles por texto libre                             | 3   | 4   | Lista cerrada + advertencia                                             | Lautaro |
| R10 | Soporte supera al ingreso                                   | 3   | 3   | Alcance y horas medidas                                                 | Hermana |
| R11 | Dos personas, poco tiempo                                   | 4   | 4   | Alcance chico, ritmo semanal, automatizar                               | Los dos |
| R12 | Conflicto de nombre/marca                                   | 3   | 3   | Búsqueda INPI, plan B                                                   | Los dos |
| R13 | Dependencia de Supabase                                     | 2   | 3   | SQL estándar, migraciones versionadas                                   | Lautaro |
| R14 | Inflación y precios en pesos                                | 4   | 3   | Definir moneda y ajuste                                                 | Los dos |
| R15 | Rotación alta/estacionalidad (churn)                        | 3   | 3   | Onboarding rápido, pausar plan                                          | Hermana |
| R16 | Expectativa de WhatsApp                                     | 3   | 3   | Email + in-app; evaluar después                                         | Lautaro |
| R17 | Conflicto de canal con profesionales de RR. HH.             | 3   | 3   | Definir DEC-016                                                         | Hermana |
| R18 | Funciones prometidas que no existen                         | 2   | 5   | Regla: no vender lo no disponible                                       | Los dos |
| R19 | Offline mal implementado                                    | 2   | 4   | No incluir en MVP                                                       | Lautaro |
| R20 | Pérdida de datos                                            | 2   | 5   | Backups y simulacro de restauración                                     | Lautaro |
| R21 | Se confunde la estimación de Costos con una liquidación     | 3   | 5   | Rótulo permanente, textos legales, sin recibos, comunicación cuidada    | Los dos |
| R22 | Reglas de pago mal configuradas generan costos erróneos     | 4   | 4   | Explicación línea por línea, vista previa, plantillas revisadas         | Lautaro |
| R23 | Los negocios no quieren cargar tarifas                      | 3   | 5   | Validar con «Costos concierge» antes de construir C1                    | Hermana |
| R24 | El motor tiene errores sutiles                              | 3   | 5   | Casos dorados, paquete puro, pruebas servidor/cliente                   | Lautaro |
| R25 | Uso del producto para ocultar o encubrir información        | 2   | 5   | Sin borrado, historial, términos, comunicación sin sugerir informalidad | Los dos |
| R26 | Alcance de Costos (137 d) inviable para una persona         | 4   | 4   | Tramos, palancas, concierge, apoyo externo (DEC-035)                    | Los dos |

---

## 16. Checklists

### Antes de abrir el primer piloto con datos reales

- [ ] Rubro elegido con evidencia
- [ ] Prototipo probado con 3 a 5 personas
- [ ] Tests de aislamiento en CI en verde
- [ ] Backup activado y restauración probada
- [ ] Email con SPF/DKIM/DMARC
- [ ] Términos, privacidad y contrato de tratamiento firmados
- [ ] Aviso de privacidad para empleados
- [ ] Criterio de éxito del piloto firmado
- [ ] Soporte definido (canal, horario, responsable)
- [ ] Datos de prueba ficticios eliminados de producción

### Antes de cobrar

- [ ] Alta fiscal y facturación resueltas
- [ ] Precio, moneda y ajuste definidos
- [ ] Planes y límites cargados
- [ ] Política de cancelación y exportación de datos
- [ ] Contrato de servicio

### Antes de ofrecer Costos a un cliente

- [ ] Validado con el piloto que cargarían tarifas (Costos concierge)
- [ ] Textos legales de la sección 14.3 de `10_MODULO_COSTOS.md` revisados por un profesional
- [ ] Rótulo «Estimación» en todas las pantallas con importes
- [ ] Visibilidad por defecto restrictiva (encargados `none`, empleados `off`)
- [ ] Casos dorados del motor en verde en CI
- [ ] Tests de seguridad de Costos en verde (T-23 a T-30)
- [ ] Aviso de privacidad para empleados actualizado si «Mi estimación» está habilitada
- [ ] Plantillas de reglas (si se ofrecen) con fuente, vigencia y revisor

### Antes de vender una función

- [ ] Existe, está probada y incluida en el plan contratado

---

## 17. Cómo mantener estos documentos

- Toda decisión que cambie el alcance actualiza la **sección 4** de este documento.
- Cada requisito de los backlogs tiene ID estable (`FE-…`, `BE-…`). Las reglas de Costos viven en `10_MODULO_COSTOS.md`.
- Cada regla laboral que se automatice: fuente oficial, vigencia, ámbito, revisor, fecha de revisión y pruebas. **Sin revisión profesional no se codifica ni se publica.**
- Los documentos se mantienen en Markdown dentro del repositorio; los PDF se regeneran con el script incluido.
- Control de cambios de pedidos: Bug · Mejora · Nueva funcionalidad · Personalización. Nada entra a una fecha de entrega sin revisar tiempo, costo, seguridad y pruebas.

> Aviso final: este material es una base de producto y gestión. No es asesoramiento jurídico, contable ni laboral.
