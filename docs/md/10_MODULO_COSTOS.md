# NEXO Costos — Especificación completa del módulo

**Versión 1.0 · 28 de noviembre de 2026**
**Para:** los dos fundadores, desarrollo, RR. HH., diseño y ventas.
**Dueños:** Lic. en RR. HH. (reglas de dominio, textos, validación) y desarrollador (motor, datos, seguridad).
**Estado:** especificación para ratificar. Las reglas marcadas **[VALIDAR RR. HH.]** son propuestas de trabajo; las marcadas **[CONSULTAR PROFESIONAL]** requieren abogado/a laboralista o contador/a antes de programarse o venderse.

> **Qué es este documento.** Es la fuente de verdad del módulo **Costos**: el que responde «¿cuánto me cuesta cada persona, cada turno, cada día y cada mes?». Reúne el objetivo, las reglas, ejemplos numéricos resueltos, pantallas, motor de cálculo, modelo de datos, seguridad, límites legales, pruebas y plan de entrega. Reemplaza lo que decían los documentos anteriores sobre «preliquidación estimativa».

---

## 0. El módulo en una página

**Problema.** Hoy el dueño sabe cuántas horas trabajó cada persona (si las junta) pero **no sabe cuánto le cuesta** hasta que liquida, y para entonces ya no puede cambiar nada. Excel no conecta horario, asistencia y costo; hay que rearmarlo todos los meses.

**Qué hace NEXO Costos.**

1. Guarda **cómo se paga a cada persona** (por hora, por día o por mes) con historial de vigencias.
2. Aplica las **reglas que define el negocio**: recargo nocturno, fines de semana, feriados, franco trabajado y horas extra por tramos.
3. Suma **bonus, presentismo, beneficios y descuentos** configurables.
4. Trata las **ausencias** según una política propia (avisó o no, justificada o no, se paga o no).
5. Lleva **vacaciones y francos** con saldo informativo.
6. Entrega el **costo estimado por hora, por día, por semana y por mes**, por persona, sector y sucursal, con **cada línea explicada** (qué horas, qué regla, qué fórmula).
7. Lo hace **antes** de que pase: mientras armás la semana ves cuánto cuesta, cuánto te desviás del presupuesto y cuántas horas extra estás generando.

**Qué NO es.** No es un sistema de liquidación de sueldos, no emite recibos, no calcula aportes ni retenciones oficiales, no se conecta con ARCA y **no reemplaza a tu contador**. Todo monto se rotula **«Estimación»**.

**Por qué no Excel.** Porque el costo se calcula **solo, desde los turnos y la asistencia reales**, se ve **antes de publicar el horario**, deja **historial de cada cambio de tarifa y de regla**, explica **cada número** y llega al empleado como **comprobante** de sus horas.

---

## 1. Objetivos, alcance y límites

### 1.1 Objetivos

| #   | Objetivo                                                                               | Cómo se mide                                                                           |
| --- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| O1  | Que el dueño sepa cuánto cuesta cada persona, turno, día y mes **sin armar planillas** | % de negocios activos que consultan Costos al menos una vez por semana                 |
| O2  | Que pueda **decidir antes de publicar** el horario                                     | % de semanas publicadas con costo proyectado visto                                     |
| O3  | Que pueda **detectar desvíos** (extras, ausentismo, presupuesto)                       | Tiempo desde que ocurre un desvío hasta que se ve                                      |
| O4  | Que el cálculo sea **explicable y reproducible**                                       | 100 % de los montos tienen una línea de explicación y un snapshot al cerrar el período |
| O5  | Que el empleado entienda **qué cobra y por qué** (si el negocio lo habilita)           | Adopción y consultas de «Mi estimación»                                                |

### 1.2 Fuera de alcance (siempre)

- Liquidación definitiva de haberes y **recibos de sueldo**.
- Cálculo de **aportes, contribuciones, retenciones, Ganancias o cargas sociales oficiales** (solo existen porcentajes **configurables** que el negocio decide).
- Presentaciones ante ARCA u otros organismos; **registración** de trabajadores.
- Cálculo automático de **indemnizaciones**, liquidación final o aguinaldo definitivo.
- Determinar si una ausencia está **justificada legalmente** o qué corresponde pagar por ley.
- Asesoramiento legal, contable o laboral.

### 1.3 Principio de neutralidad

El motor es **neutro y configurable**: el negocio define sus reglas y NEXO las aplica. **NEXO no pregunta ni registra la situación registral de las personas**, y **no existe un modo «sin reglas» ni uno «con leyes»**. Lo que sí existe son **plantillas de reglas opcionales**, revisadas por un profesional, con fuente y fecha de vigencia, que el negocio puede copiar y editar (ver sección 14).

---

## 2. Alcance por tramos de entrega

| Tramo  | Nombre                             | Qué incluye                                                                                                                                                                                                                                                                                                                                    |
| ------ | ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **C1** | **Costos esenciales**              | Esquema de pago por persona · reglas de recargo y horas extra · adicionales, beneficios y descuentos · política de ausencias y clasificación de faltas · vacaciones y francos con saldo informativo · feriados · motor de cálculo con explicación · costo por persona, hora, día y mes · reportes básicos y CSV · «Mi estimación» del empleado |
| **C2** | **Costos que hacen la diferencia** | **Costo en vivo en el calendario** · simulador «¿qué pasa si…?» y escenarios · presupuestos y alertas · panel con tendencias · planificado vs. real en plata · actualización masiva de tarifas e importación · congelado al cerrar el período · plantillas de reglas revisadas · sugerencias de redistribución                                 |
| **C3** | **Gestión avanzada**               | Ventas y **costo laboral sobre ventas** · **dotación objetivo** y cobertura por franja · indicadores de rotación                                                                                                                                                                                                                               |

**Orden de entrega recomendado:** Tramo A (asistencia) → **C1** → resto del Tramo B → **C2** → **C3**.
C1 **no depende** de la bandeja de solicitudes del Tramo B: las ausencias se pueden registrar directamente por el encargado. Sí depende de los **bloques de franco/ausencia/vacaciones** (BE-602) y de los **feriados**.

---

## 3. Usuarios, permisos y privacidad

### 3.1 Quién ve qué

| Dato                                        |    Administrador    |             Encargado             |                 Empleado                  |
| ------------------------------------------- | :-----------------: | :-------------------------------: | :---------------------------------------: |
| Tarifas individuales                        |         Sí          | **No** por defecto (configurable) | Solo la propia, si el negocio lo habilita |
| Costo total del negocio / sucursal / sector |         Sí          |        Según configuración        |                    No                     |
| Costo proyectado del horario                |         Sí          |        Según configuración        |                    No                     |
| Costo por persona                           |         Sí          |        Según configuración        |              Solo el propio               |
| Reglas de pago y políticas                  |     Sí (editar)     |     Ver, según configuración      |                    No                     |
| Clasificar ausencias (avisó / justificada)  |         Sí          |         Sí, en su alcance         |                    No                     |
| «Mi estimación del mes»                     | Sí (si es empleado) |        Sí (si es empleado)        |       Sí, si el negocio lo habilita       |
| Exportar costos                             |         Sí          |                No                 |                    No                     |

### 3.2 Configuración de visibilidad (por negocio)

| Opción                      | Valores                                                                                 | Por defecto |
| --------------------------- | --------------------------------------------------------------------------------------- | ----------- |
| Visibilidad para encargados | `none` · `totals` (totales sin desglose por persona) · `per_person`                     | **`none`**  |
| Estimación para empleados   | `off` · `hours` (solo horas) · `total` (horas + monto) · `breakdown` (monto + desglose) | **`off`**   |

**Por qué estos valores.** La remuneración es información sensible. El negocio decide qué muestra; el valor por defecto es el más restrictivo.

### 3.3 Permisos nuevos (catálogo)

| Permiso                    | Admin |         Encargado         |         Empleado          |
| -------------------------- | :---: | :-----------------------: | :-----------------------: |
| `compensation.read`        |  Sí   |             –             |             –             |
| `compensation.write`       |  Sí   |             –             |             –             |
| `costs.read_all`           |  Sí   |             –             |             –             |
| `costs.read_totals`        |  Sí   | Si el negocio lo habilita |             –             |
| `costs.read_scope_persons` |  Sí   | Si el negocio lo habilita |             –             |
| `costs.export`             |  Sí   |             –             |             –             |
| `pay_rules.write`          |  Sí   |             –             |             –             |
| `absences.classify`        |  Sí   |      Sí (su alcance)      |             –             |
| `self.estimate`            |  Sí   |            Sí             | Si el negocio lo habilita |

### 3.4 Principios de privacidad

- **Minimización:** solo se guardan importes de pago y reglas. Nada de CBU, CUIL, DNI ni datos bancarios.
- **Separación:** las tablas de remuneración tienen políticas propias; **no** se exponen en vistas generales ni en el directorio de equipo.
- **Un empleado nunca ve montos de otra persona.**
- **Auditoría:** todo cambio de tarifa, regla, política o visibilidad queda registrado (quién, cuándo, antes/después, motivo). Las **exportaciones** también.
- **Textos libres sin datos de salud:** el campo de nota en ausencias advierte no escribir datos de salud.
- Retención y eliminación: decisión pendiente (ver 18).

---

## 4. Conceptos del módulo

| Término                        | Definición                                                                                                              |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| **Esquema de pago**            | Cómo se paga a una persona: por hora, por día o por mes, con importe y vigencia                                         |
| **Vigencia**                   | Rango de fechas en que un esquema o regla aplica. Cambiarlo crea una **nueva versión**, no pisa la anterior             |
| **Tarifa horaria equivalente** | Valor de la hora usado para recargos. En esquema mensual o diario se deriva con un divisor configurable                 |
| **Segmento**                   | Tramo de tiempo trabajado, cortado por día local y por franja horaria, sobre el que se aplican reglas                   |
| **Regla de pago**              | Condición + multiplicador (nocturno, fin de semana, feriado, franco trabajado, hora extra)                              |
| **Política de combinación**    | Cómo se combinan varias reglas sobre el mismo tramo: el mayor, sumar o multiplicar                                      |
| **Adicional**                  | Importe que se suma: bonus, presentismo, por objetivo                                                                   |
| **Beneficio**                  | Viático, comida, transporte, uniforme u otro, con o sin valor monetario                                                 |
| **Descuento**                  | Importe que se resta, definido por el negocio                                                                           |
| **Política de ausencias**      | Matriz que define qué pasa con el pago según categoría, aviso y justificación                                           |
| **Base de cálculo**            | Sobre qué horas se calcula: **planificado** (turnos), **real** (marcaciones pendientes y aprobadas) o **real aprobado** |
| **Corrida (run)**              | Un cálculo guardado de un período con la configuración usada                                                            |
| **Línea de costo**             | Un renglón del resultado, con su explicación                                                                            |
| **Congelado**                  | Corrida guardada al cerrar el período, inmodificable                                                                    |
| **Estimación**                 | Rótulo obligatorio: no es recibo ni liquidación                                                                         |
| **Costo efectivo por hora**    | Costo total de la persona ÷ horas trabajadas                                                                            |

---

## 5. Reglas de dominio **[VALIDAR RR. HH.]**

### 5.1 Esquema de pago

| Tipo         | Importe    | Se usa para                                                                           |
| ------------ | ---------- | ------------------------------------------------------------------------------------- |
| **Por hora** | `$ / hora` | Costo = horas × tarifa                                                                |
| **Por día**  | `$ / día`  | Costo = días trabajados × importe (con horas por día configurables para los recargos) |
| **Mensual**  | `$ / mes`  | Costo = importe fijo del mes (con prorrateo si hay cambio de vigencia)                |

- Cada persona puede tener **varios esquemas en el tiempo** (vigencias), nunca superpuestos.
- Cambiar una tarifa pide **fecha de vigencia** y **motivo**; el historial es visible.
- **Tarifa horaria equivalente:**
  - Por hora: la propia tarifa.
  - Por día: `importe ÷ horas por día` (por defecto 8, configurable por persona o negocio).
  - Mensual: `importe ÷ divisor mensual de horas` (por defecto 200, **configurable**) **[VALIDAR RR. HH. / CONSULTAR PROFESIONAL]**.
- **Prorrateo mensual:** si el esquema cambia a mitad de mes, se prorratea por **días corridos** de cada vigencia.
- **Moneda:** pesos argentinos por defecto. Importes con 2 decimales.

### 5.2 De la jornada a los segmentos

El cálculo parte de los **turnos** (planificado) o de las **jornadas** (real). Cada jornada se **corta en segmentos** por:

1. **Día local** del negocio (medianoche en su zona horaria).
2. **Franjas horarias** definidas en las reglas (por ejemplo, nocturna).
3. **Tipo de día** (hábil, sábado, domingo, feriado, franco).

Todo se mide en **minutos** y se convierte a horas al calcular el importe. Un turno 22:00–06:00 se parte en dos segmentos por día local, y cada uno recibe el tipo de día que le corresponde.

### 5.3 Tipo de día

Prioridad de clasificación de cada segmento: **feriado > franco trabajado > domingo > sábado > día hábil**.

| Tipo                 | Cómo se determina                                                                                                     |
| -------------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Feriado**          | Calendario de feriados (nacionales cargados como informativos **[VERIFICAR cada año]**, más días propios del negocio) |
| **Franco trabajado** | La persona tenía un bloque de franco ese día y trabajó                                                                |
| **Domingo / sábado** | Día de la semana local. El sábado puede arrancar a una **hora configurable** (por ejemplo, 13:00)                     |
| **Hábil**            | Todo lo demás                                                                                                         |

NEXO **no determina cuándo corresponde pagar un feriado ni cómo**: el negocio configura el multiplicador que aplicará.

### 5.4 Reglas de recargo

Cada regla tiene: **nombre, tipo, parámetros, multiplicador, alcance, prioridad y vigencia**.

| Tipo                                 | Parámetros                                                          | Ejemplo de configuración (ilustrativo)        |
| ------------------------------------ | ------------------------------------------------------------------- | --------------------------------------------- |
| **Franja horaria** (p. ej. nocturna) | desde, hasta (puede cruzar la medianoche)                           | 22:00–06:00 ×1,20                             |
| **Tipo de día**                      | sábado (desde hora X), domingo, feriado                             | Domingo ×2,00                                 |
| **Franco trabajado**                 | –                                                                   | ×2,00                                         |
| **Hora extra**                       | base (diaria, semanal o mensual), umbral en horas, tramo (de h a h) | Diaria > 8 h: primeras 2 h ×1,50; luego ×2,00 |

> **Importante:** todos los porcentajes y multiplicadores de este documento son **valores ilustrativos para explicar el funcionamiento**. **No son reglas legales.** Qué corresponde en cada caso depende de la actividad, el convenio, la jurisdicción y la normativa vigente, y lo define el negocio con su contador o abogado.

**Alcance de una regla:** todo el negocio, un puesto, un sector, una sucursal o una persona. La más específica gana ante igualdad de prioridad.

### 5.5 Horas extra

- **Base:** una regla de hora extra mide horas **por día**, **por semana** (la semana arranca el lunes, configurable) o **por mes**.
- **Tramos:** cada regla cubre un rango (por ejemplo, de 0 a 2 h extra y de 2 h en adelante). Se pueden definir tantos como se necesite.
- **Qué cuenta como extra:** los minutos que superan el umbral. El umbral puede ser un número fijo de horas o **«más de lo planificado»** (horas por encima del turno asignado).
- **Autorización:** el negocio puede exigir que las horas extra sean **autorizadas**. Las no autorizadas se calculan igual en la estimación pero aparecen señaladas como «Sin autorizar».
- **Varias reglas de extra a la vez** (diaria y semanal): se evalúan todas y se combinan con la política de combinación; **no se cuenta dos veces la misma hora**.

### 5.6 Política de combinación **[VALIDAR RR. HH. / CONSULTAR PROFESIONAL]**

Cuando un mismo tramo cumple varias reglas (por ejemplo, domingo + nocturno + hora extra):

| Política                   | Cálculo del multiplicador final | Cuándo usarla                                 |
| -------------------------- | ------------------------------- | --------------------------------------------- |
| **El mayor** (por defecto) | `máx(m₁, m₂, …)`                | Cuando el negocio no acumula recargos         |
| **Sumar**                  | `1 + Σ(mᵢ − 1)`                 | Cuando los recargos se acumulan sobre la base |
| **Multiplicar**            | `Π mᵢ`                          | Cuando los recargos se aplican en cascada     |

Es una **decisión del negocio**, configurable. NEXO muestra siempre cuál política se usó.

### 5.7 Adicionales (bonus)

| Tipo de cálculo           | Descripción                                                                  | Ejemplo (ilustrativo)      |
| ------------------------- | ---------------------------------------------------------------------------- | -------------------------- |
| **Fijo por período**      | Importe fijo en el mes                                                       | Bonus de $50.000           |
| **Porcentaje de la base** | % de lo ganado por tarifa base                                               | Presentismo 8 %            |
| **Por hora trabajada**    | Importe × horas                                                              | $200 por hora              |
| **Por turno**             | Importe × cantidad de turnos                                                 | $2.000 por turno de cierre |
| **Por día trabajado**     | Importe × días con al menos 1 h trabajada                                    | –                          |
| **Manual**                | Lo carga un responsable con motivo (por objetivo, propinas informadas, etc.) | Bonus por objetivo         |

**Condiciones configurables** (todas opcionales y combinables):

- Sin faltas injustificadas en el período.
- Máximo de llegadas tarde (con la tolerancia definida en 5.12).
- Mínimo de horas trabajadas.
- Antigüedad mínima.

Si no se cumple la condición, el adicional **no se suma** y la línea lo explica («No se aplicó: tuvo 1 falta injustificada»).

### 5.8 Beneficios

| Cálculo             | Ejemplo                                  |
| ------------------- | ---------------------------------------- |
| Por día trabajado   | Comida $3.000                            |
| Por período         | Transporte $40.000                       |
| Por turno           | Viático $1.500                           |
| Sin valor monetario | «Obra social privada» (solo informativo) |

Cada beneficio tiene la opción **«incluir en el costo»**. Los de valor no monetario se muestran, pero no suman.

### 5.9 Descuentos

El negocio puede definir descuentos (por ejemplo, por falta injustificada de una persona con esquema mensual, o por adelantos en una etapa posterior).

- Siempre con **motivo, importe o fórmula y vigencia** visibles.
- **Nunca automáticos sin configuración explícita.**
- **[CONSULTAR PROFESIONAL]:** existen límites normativos a los descuentos sobre remuneraciones. NEXO muestra una advertencia al crearlos y no los aplica por defecto.

### 5.10 Ausencias

**Cómo se registra una ausencia.** Puede venir de una solicitud aprobada, de una carga del encargado o de la **bandeja «Ausencias por clasificar»** (turnos publicados sin ninguna marcación ni bloque).

**Cada ausencia tiene:**

| Dato              | Valores                                                                              |
| ----------------- | ------------------------------------------------------------------------------------ |
| **Categoría**     | Lista cerrada configurable (por ejemplo: Personal, Trámite, Familiar, Estudio, Otra) |
| **¿Avisó?**       | Sí / No (y cuándo: antes o después del inicio del turno)                             |
| **¿Justificada?** | Sí / No — **decisión administrativa del negocio**                                    |
| **Nota**          | Texto corto, con advertencia de no escribir datos de salud                           |

**Política de ausencias (matriz editable).** Para cada combinación de **categoría × avisó × justificada**, el negocio define:

| Efecto en el pago                   | Qué hace                                                        |
| ----------------------------------- | --------------------------------------------------------------- |
| **Se paga**                         | Cuenta las horas programadas como «ausencia paga» a tarifa base |
| **No se paga**                      | No suma costo                                                   |
| **Se descuenta**                    | Resta un importe: `horas o días × factor`                       |
| **Cuenta como falta injustificada** | Sí / No (afecta presentismo y condiciones)                      |

**Matriz por defecto (propuesta editable):**

| ¿Avisó? | ¿Justificada? | Efecto propuesto | Cuenta como injustificada |
| ------- | ------------- | ---------------- | ------------------------- |
| Sí      | Sí            | Se paga          | No                        |
| Sí      | No            | No se paga       | Sí                        |
| No      | Sí            | No se paga       | No                        |
| No      | No            | No se paga       | Sí                        |

> **Aprobar o clasificar una ausencia en NEXO es una decisión administrativa del negocio.** No determina si está justificada legalmente ni qué corresponde pagar por ley.

**Por tipo de esquema:**

- **Por hora / por día:** si no se paga, simplemente no suma costo.
- **Mensual:** si no se paga, aplica el **descuento diario** = `mensual ÷ divisor diario` (por defecto 30, configurable) **[VALIDAR RR. HH.]**.

### 5.11 Vacaciones y días de descanso

**Vacaciones.**

- El negocio define una **tabla de días por antigüedad** (por ejemplo: de 0 a 5 años = X días, de 5 a 10 = Y días…). NEXO la usa para el **saldo informativo**. Los valores **los carga el negocio**; opcionalmente una **plantilla revisada** los propone **[CONSULTAR PROFESIONAL]**.
- **Antigüedad** = fecha de ingreso cargada en la ficha (campo opcional).
- **Saldo** = días que le corresponden − días tomados (vacaciones aprobadas) ± **ajustes manuales con motivo**.
- **Costo de las vacaciones** según el modo elegido:
  - **Incluidas en el mensual** (para esquemas mensuales: no suman costo extra).
  - **Horas programadas × tarifa** (para esquemas por hora o por día).
  - **Promedio diario × tarifa** (para casos variables).

**Días de descanso (francos).**

- Se registran como bloques en el calendario.
- Un turno asignado sobre un franco genera un aviso («Luis tiene franco ese día») y, si se trabaja, se clasifica como **franco trabajado** para las reglas de pago.
- NEXO puede mostrar el **conteo de francos** de la semana y del mes por persona.

### 5.12 Llegadas tarde y tolerancia

- La **tolerancia** (por defecto 10 minutos, configurable) sirve **solo para indicadores y condiciones de adicionales** (por ejemplo, presentismo).
- **Nunca modifica las horas registradas**: la asistencia sigue siendo exacta.
- Una llegada tarde = entrada posterior al inicio del turno más la tolerancia.

### 5.13 Provisiones y costo del empleador

Para que el dueño vea el **costo total** de una persona, el negocio puede configurar:

| Concepto                    | Cómo funciona                                                      | Por defecto                 |
| --------------------------- | ------------------------------------------------------------------ | --------------------------- |
| **Costo del empleador (%)** | Porcentaje sobre la remuneración estimada (contribuciones y otros) | **0 %**                     |
| **Provisión de aguinaldo**  | Fracción mensual sobre base + recargos                             | Desactivada (ejemplo: 1/12) |
| **Provisión de vacaciones** | Porcentaje mensual                                                 | Desactivada                 |

**NEXO no sugiere valores legales.** Los porcentajes los define el negocio con su contador y se muestran como **«Provisiones y costos asociados (configurados por el negocio)»**.

### 5.14 Redondeo y períodos

- Cada **línea** se redondea a 2 decimales (mitad hacia arriba). Los **totales suman las líneas ya redondeadas**.
- Períodos: **día, semana, quincena y mes**. El mes se corta por fecha local.
- Un turno que cruza el corte de período asigna **cada segmento al período que le corresponde** por su día local.

### 5.15 Bases de cálculo

| Base              | Usa                             | Para qué                              |
| ----------------- | ------------------------------- | ------------------------------------- |
| **Planificado**   | Turnos (borrador y publicados)  | Proyectar y decidir antes de publicar |
| **Real (todo)**   | Jornadas pendientes y aprobadas | Seguimiento durante el mes            |
| **Real aprobado** | Solo jornadas aprobadas         | Cierre del período                    |

Cada resultado indica **qué base** se usó.

---

## 6. Ejemplos resueltos

> **Todos los importes y porcentajes son inventados y sirven para ilustrar.** No son valores de mercado ni reglas legales.

### Ejemplo A — Persona por hora con extras y domingo

**Datos:** tarifa **$5.000/h**. Reglas: domingo ×2,00; hora extra diaria (> 8 h) primeras 2 h ×1,50 y luego ×2,00. Política: **el mayor**.

| Día              |  Horas | Cálculo                      |      Importe |
| ---------------- | -----: | ---------------------------- | -----------: |
| Lunes            |      8 | 8 × 5.000                    |      $40.000 |
| Martes           |      8 | 8 × 5.000                    |      $40.000 |
| Miércoles        |     10 | 8 × 5.000 + 2 × 5.000 × 1,50 |      $55.000 |
| Jueves           |      8 | 8 × 5.000                    |      $40.000 |
| Viernes          |      8 | 8 × 5.000                    |      $40.000 |
| Domingo          |      6 | 6 × 5.000 × 2,00             |      $60.000 |
| **Total semana** | **48** |                              | **$275.000** |

- **Costo efectivo por hora:** 275.000 ÷ 48 = **$5.729,17**.
- **Costo promedio por día trabajado:** 275.000 ÷ 6 = **$45.833,33**.

**Variante: domingo de 10 horas** (horas 9 y 10 son extra _y_ domingo):

| Política        | Cálculo                                          |      Domingo |
| --------------- | ------------------------------------------------ | -----------: |
| **El mayor**    | 10 × 5.000 × 2,00                                | **$100.000** |
| **Sumar**       | 8 × 5.000 × 2,00 + 2 × 5.000 × (1 + 1,00 + 0,50) | **$105.000** |
| **Multiplicar** | 8 × 5.000 × 2,00 + 2 × 5.000 × (2,00 × 1,50)     | **$110.000** |

La diferencia entre políticas es de $10.000 en un solo día: por eso es una **decisión explícita del negocio**.

### Ejemplo B — Persona con sueldo mensual, recargo nocturno, presentismo y beneficios

**Datos:** mensual **$1.200.000**; divisor mensual **200 h** → tarifa equivalente **$6.000/h**. Nocturno 22:00–06:00 ×1,20. Presentismo 8 % de la base con condición «sin faltas injustificadas». Comida $3.000 por día trabajado. Mes con 22 días trabajados y **4 turnos nocturnos de 8 h**.

| Concepto                                                 | Cálculo                             |        Importe |
| -------------------------------------------------------- | ----------------------------------- | -------------: |
| Base mensual                                             |                                     |     $1.200.000 |
| Recargo nocturno                                         | 4 turnos × 8 h × 6.000 × (1,20 − 1) |        $38.400 |
| Presentismo (se cumple)                                  | 8 % × 1.200.000                     |        $96.000 |
| Beneficio comida                                         | 22 × 3.000                          |        $66.000 |
| **Costo estimado del mes**                               |                                     | **$1.400.400** |
| Provisión de aguinaldo (ejemplo 1/12 de base + recargos) | (1.200.000 + 38.400) ÷ 12           |       $103.200 |
| **Costo con provisiones**                                |                                     | **$1.503.600** |

- **Por día trabajado:** 1.400.400 ÷ 22 = **$63.654,55**.
- **Por hora trabajada (22 × 8 = 176 h):** 1.400.400 ÷ 176 = **$7.956,82**.

### Ejemplo C — Ausencias (turno de 8 h un jueves)

**Persona por hora ($5.000/h), con presentismo y la matriz por defecto:**

| Caso | ¿Avisó? | ¿Justificada?                  |                      Efecto en el costo | Presentismo               |
| ---- | ------- | ------------------------------ | --------------------------------------: | ------------------------- |
| 1    | No      | No                             |                                      $0 | Se pierde (injustificada) |
| 2    | Sí      | No                             |                                      $0 | Se pierde (injustificada) |
| 3    | Sí      | Sí, **con política «se paga»** | 8 × 5.000 = **$40.000** (ausencia paga) | Se mantiene               |
| 4    | No      | Sí                             |                                      $0 | Se mantiene               |

**Persona mensual ($1.200.000, divisor diario 30), falta injustificada con descuento:**
Descuento = 1.200.000 ÷ 30 = **$40.000** → costo del mes **$1.160.000**.

La explicación de cada caso aparece en la línea correspondiente.

### Ejemplo D — Costo del horario antes de publicar

**Semana a publicar** (6 personas por hora), presupuesto semanal **$1.200.000**:

| Componente                     |                Importe |
| ------------------------------ | ---------------------: |
| Horas regulares                |             $1.050.000 |
| Horas extra proyectadas (30 h) |               $150.000 |
| Recargo de fin de semana       |                $75.000 |
| **Costo proyectado**           |         **$1.275.000** |
| Presupuesto                    |             $1.200.000 |
| **Desvío**                     | **+$75.000 (+6,25 %)** |

NEXO avisa: _«El horario proyecta 30 horas extra. Estás $75.000 por encima del presupuesto.»_ Al mover un turno en el calendario, el costo se actualiza al instante.

### Ejemplo E — Planificado vs. real

|                               |               Importe |
| ----------------------------- | --------------------: |
| Costo planificado (publicado) |            $1.275.000 |
| Costo real de la semana       |            $1.318.500 |
| **Desvío**                    | **+$43.500 (+3,4 %)** |

**Qué lo explica:**

| Causa                             |       Efecto |
| --------------------------------- | -----------: |
| Horas extra no planificadas (9 h) |     +$52.500 |
| Ausencias no pagas                |      −$9.000 |
| **Total**                         | **+$43.500** |

### Ejemplo F — Vacaciones

- **Por hora**, 5 días de 8 h, modo «horas programadas × tarifa»: 5 × 8 × 5.000 = **$200.000** (se muestra como «Vacaciones»).
- **Mensual**, modo «incluidas en el mensual»: **$0 adicionales** (se muestra «Incluidas en el sueldo mensual»).
- **Saldo informativo:** le corresponden 14 días (según la tabla del negocio para su antigüedad), tomó 5 → **saldo 9 días**.

---

## 7. Ejemplo de configuración inicial por rubro (ilustrativo)

Sirve para que el asistente de configuración proponga un punto de partida. **No son valores legales.** Cada negocio los ajusta con su contador.

| Elemento            | Gastronomía (ejemplo)                                | Comercio (ejemplo)               |
| ------------------- | ---------------------------------------------------- | -------------------------------- |
| Esquema habitual    | Por hora o mensual                                   | Mensual                          |
| Franja nocturna     | 22:00–06:00                                          | 21:00–06:00                      |
| Sábado              | Desde 13:00                                          | Desde 13:00                      |
| Domingo             | Multiplicador configurable                           | Multiplicador configurable       |
| Feriado             | Multiplicador configurable                           | Multiplicador configurable       |
| Hora extra          | Diaria > 8 h, 2 tramos                               | Semanal, 2 tramos                |
| Adicionales típicos | Presentismo, bonus por objetivo, propinas informadas | Presentismo, comisiones (manual) |
| Beneficios típicos  | Comida, viático                                      | Viático                          |
| Ausencias           | Matriz por defecto                                   | Matriz por defecto               |

> Los **valores numéricos** quedan **vacíos** hasta que el negocio (o una plantilla revisada) los complete. El asistente **no precarga porcentajes** como si fueran obligatorios.

---

## 8. Pantallas y flujos

### 8.1 Mapa de rutas

| Ruta                                    | Pantalla                             | Rol                                | Tramo   |
| --------------------------------------- | ------------------------------------ | ---------------------------------- | ------- |
| `/app/costos`                           | Panel de Costos                      | Admin (y encargado si se habilita) | C1 / C2 |
| `/app/costos/personas/:id`              | Costo de una persona y explicación   | Admin                              | C1      |
| `/app/costos/reportes`                  | Reportes y exportación               | Admin                              | C1      |
| `/app/costos/presupuestos`              | Presupuestos y alertas               | Admin                              | C2      |
| `/app/asistencia/ausencias`             | Ausencias por clasificar             | Admin / Encargado                  | C1      |
| `/app/configuracion/costos/ajustes`     | Ajustes generales                    | Admin                              | C1      |
| `/app/configuracion/costos/reglas`      | Reglas de pago                       | Admin                              | C1      |
| `/app/configuracion/costos/adicionales` | Adicionales, beneficios y descuentos | Admin                              | C1      |
| `/app/configuracion/costos/ausencias`   | Política de ausencias                | Admin                              | C1      |
| `/app/configuracion/costos/vacaciones`  | Vacaciones y francos                 | Admin                              | C1      |
| `/app/configuracion/costos/plantillas`  | Plantillas de reglas                 | Admin                              | C2      |
| `/app/horarios`                         | Calendario **con costo en vivo**     | Admin / Encargado                  | C2      |
| `/app/mi/estimacion`                    | Mi estimación del mes                | Empleado                           | C1      |

### 8.2 Asistente de configuración (primera vez)

1. **Moneda y reglas generales:** moneda, semana, divisores.
2. **¿Cómo pagás?** Por hora, por día o mensual (por persona o por puesto).
3. **Tarifas:** cargar a mano o importar planilla.
4. **Recargos:** elegir los que usás (nocturno, sábado, domingo, feriado, extras) y completar los valores.
5. **Ausencias:** revisar la matriz por defecto.
6. **Listo:** se muestra el primer costo estimado del mes.

Cada paso se puede saltar y retomar. El asistente nunca completa valores «legales» por su cuenta.

### 8.3 Costo en vivo en el calendario (C2)

![Calendario con costo proyectado, presupuesto y alerta de horas extra](../branding/examples/36-costos-calendario.png)

- Barra superior con **costo proyectado de la semana**, presupuesto y desvío.
- Por **día** (pie de la columna) y por **persona** (columna derecha): costo y horas.
- **Insignias** cuando una persona proyecta horas extra o supera su tope semanal.
- Al **crear, mover o borrar un turno**, los números se actualizan al instante.
- **Vista por sector y por sucursal.**
- Se respeta la **visibilidad** configurada (un encargado sin permiso no ve montos).

### 8.4 Simulador «¿qué pasa si…?» y escenarios (C2)

- «Si agrego este turno, ¿cuánto cambia el costo?» (se muestra la **diferencia** al arrastrar).
- **Escenarios:** duplicar la semana como borrador, modificarla y **comparar** costo, horas extra y cobertura entre versiones.
- **Sugerencias de redistribución (P2):** personas cerca de su tope semanal y personas con horas disponibles sin ausencias ni francos.

### 8.5 Panel de Costos

![Panel de Costos: costo del mes, costo por hora, horas extra, ausentismo y planificado vs. real](../branding/examples/37-costos-panel.png)

| Tarjeta                             | Qué muestra                         |
| ----------------------------------- | ----------------------------------- |
| **Costo del mes (estimación)**      | Acumulado + proyección a fin de mes |
| **Costo efectivo por hora**         | Costo total ÷ horas trabajadas      |
| **Horas extra**                     | Horas y costo, % sobre el total     |
| **Ausentismo**                      | % de horas ausentes y su costo      |
| **Planificado vs. real**            | Desvío en plata y causas            |
| **Presupuesto**                     | Consumido y proyectado              |
| **Por sector / sucursal / persona** | Barras y ranking                    |
| **Tendencia**                       | Últimos 6 meses                     |

Todo con selector de período (día, semana, mes) y de base de cálculo.

### 8.6 Costo de una persona y «¿por qué cuesta esto?»

![Explicación línea por línea del costo de una persona](../branding/examples/39-costos-explicacion.png)

- Vista **por hora, por día y por mes**.
- Cada línea tiene: **concepto, horas, tarifa, multiplicador, regla aplicada e importe**.
- Al tocar una línea se ve **qué turnos y qué jornadas** la originan y **la fórmula**.
- Etiqueta **«Estimación»** siempre visible.

### 8.7 Ausencias por clasificar

Bandeja con turnos publicados que terminaron **sin ninguna marcación ni ausencia cargada**. Para cada uno: elegir categoría, **¿avisó?**, **¿justificada?** y nota, o marcar «Trabajó» y cargar la marcación. Al clasificar se aplica la política y se notifica a quien corresponda.

### 8.8 «Mi estimación del mes» (empleado)

![Pantalla móvil «Mi estimación del mes»](../branding/examples/38-costos-comprobante.png)

- Solo se ve si el negocio la **habilita** (y según el nivel elegido).
- Muestra **horas del mes**, **monto estimado** y, si se habilita, el **desglose** (base, recargos, extras, adicionales).
- Rótulo permanente: **«Estimación. No es un recibo de sueldo.»**
- Solo datos **propios**.

### 8.9 Presupuestos y alertas (C2)

- Presupuesto **semanal o mensual**, por negocio, sucursal o sector, y **tope de horas extra**.
- Alertas (in-app y email) cuando: el proyectado supera el presupuesto, hay horas extra proyectadas sobre el tope, una persona supera su tope semanal, o hay ausencias sin clasificar.
- Los avisos **describen el hecho** («proyecta 30 h extra») y **no califican** («infracción»).

### 8.10 Actualización masiva de tarifas (C2)

- «Actualizar tarifas +X %» o «+$Y» para una selección de personas, con **fecha de vigencia**.
- **Vista previa** con antes/después e impacto en el costo mensual.
- Confirmación con motivo; queda en el historial.
- **Importación desde planilla** (CSV) de tarifas y escalas, con informe de errores.

### 8.11 Reportes y exportación

| Reporte                       | Contenido                                                                                                 |
| ----------------------------- | --------------------------------------------------------------------------------------------------------- |
| Costo por persona             | Horas, componentes, total, costo efectivo por hora                                                        |
| Costo por sector / sucursal   | Totales y participación                                                                                   |
| Por hora / día / semana / mes | Series de costo                                                                                           |
| Horas extra                   | Por persona y autorización                                                                                |
| Ausentismo                    | Días/horas, categorías, avisó/justificada, costo                                                          |
| Planificado vs. real          | Desvío y causas                                                                                           |
| **Reporte para el contador**  | Horas por tipo (normales, nocturnas, extra, feriado) y conceptos por persona, **sin afirmar liquidación** |

Exportación **CSV** (con escape de fórmulas) y **PDF**. Cada reporte indica **período, base de cálculo, filtros, versión del motor y fecha de generación**.

### 8.12 Costos y cierre de período (C2)

- Al **cerrar** un período se guarda un **snapshot de costos** (configuración, reglas y líneas) inmodificable.
- Si se **reabre**, el snapshot anterior queda guardado y se genera uno nuevo al volver a cerrar (**versiones**).
- Los reportes de períodos cerrados usan **siempre el snapshot**.

### 8.13 Ventas y costo laboral sobre ventas (C3)

- Carga **manual o CSV** de ventas por día y sucursal.
- Indicadores: **costo laboral / ventas (%)**, **ventas por hora trabajada**, **costo por franja**.
- Sirve para decidir dotación y horarios.

### 8.14 Dotación objetivo y cobertura (C3)

- El negocio define cuántas personas necesita por **franja y día** (mínimo e ideal).
- El calendario marca **faltantes y excedentes** y su **costo**.
- Alimenta las sugerencias de redistribución.

---

## 9. Lo que hace la diferencia (el «plus» frente a Excel)

| #   | Capacidad                                     | Qué resuelve                                      | Tramo |
| --- | --------------------------------------------- | ------------------------------------------------- | ----- |
| 1   | **Costo en vivo al armar el horario**         | Decidir antes de publicar                         | C2    |
| 2   | **Simulador y escenarios**                    | Comparar alternativas sin rehacer planillas       | C2    |
| 3   | **Presupuesto y alertas de horas extra**      | Detectar el desvío antes de que ocurra            | C2    |
| 4   | **Planificado vs. real en plata, con causas** | Entender por qué se desvió                        | C2    |
| 5   | **Explicación línea por línea**               | Confianza: cada número tiene su regla y sus horas | C1    |
| 6   | **Historial de tarifas y reglas**             | Saber qué valía cada cosa en cada momento         | C1    |
| 7   | **Comprobante del empleado**                  | Transparencia y adopción                          | C1    |
| 8   | **Ausencias con política propia**             | Efecto económico claro de cada falta              | C1    |
| 9   | **Actualización masiva por inflación**        | Mantener tarifas al día con vista previa          | C2    |
| 10  | **Congelado al cierre**                       | Reporte reproducible para el contador             | C2    |
| 11  | **Costo laboral sobre ventas**                | Medir productividad                               | C3    |
| 12  | **Dotación objetivo**                         | Ver faltantes y excedentes con su costo           | C3    |

**Mensaje comercial (sin promesas legales):**
_«Sabé cuánto te cuesta cada turno antes de publicarlo.»_ · _«Tu horario, tu asistencia y tu costo, conectados.»_

---

## 10. Motor de cálculo

### 10.1 Principios

1. **Función pura y determinista:** mismas entradas, mismo resultado.
2. **Un único motor** (paquete TypeScript `cost-engine`) usado por el servidor (cálculo oficial y snapshots) y por el frontend (proyección en vivo). Así los números coinciden.
3. **Versionado:** cada resultado guarda `engine_version`.
4. **Explicable:** cada línea referencia la regla y los segmentos de origen.
5. **Probado con casos dorados:** conjunto de ejemplos con resultado esperado (ver 15).
6. **Sin acceso a la base:** recibe datos ya cargados, devuelve líneas.

### 10.2 Entradas

```ts
interface EngineInput {
  period: { start: string; end: string; timezone: string }; // fechas locales
  basis: "planned" | "actual_all" | "actual_approved";
  settings: CostSettings; // divisores, política de combinación, redondeo...
  employees: EmployeeInput[]; // con plan(es) de pago vigentes en el período
  segments: WorkSegmentSource[]; // turnos o jornadas con inicio y fin (UTC) + ids de origen
  rules: PayRule[]; // reglas vigentes
  items: PayItemAssignment[]; // adicionales, beneficios, descuentos asignados
  absences: AbsenceInput[]; // con categoría, avisó, justificada
  timeOff: TimeOffBlock[]; // francos y vacaciones
  holidays: Holiday[];
  absencePolicy: AbsencePolicyRow[];
  leave: LeaveConfig; // tabla de antigüedad y modo de pago de vacaciones
  manualAdjustments: ManualAdjustment[];
}
```

### 10.3 Salida

```ts
interface EngineOutput {
  engineVersion: string;
  lines: CostLine[];        // una por concepto, persona y (opcional) día
  totals: { byEmployee: ...; byDay: ...; byBranch: ...; byDepartment: ...; overall: Money };
  indicators: { hours: ...; overtimeHours: ...; absenteeismPct: ...; lateCount: ... };
  warnings: Warning[];      // datos faltantes, tarifas sin vigencia, reglas ambiguas
}
```

### 10.4 Algoritmo (resumen)

```text
para cada persona:
  1. Resolver el esquema de pago vigente en cada día del período (puede cambiar a mitad).
  2. Calcular tarifa horaria equivalente por día.
  3. Cortar las fuentes (turnos/jornadas) en segmentos por día local.
  4. Para cada segmento:
       a. Clasificar tipo de día (feriado > franco trabajado > domingo > sábado > hábil).
       b. Cortar por franjas horarias de las reglas.
       c. Marcar minutos como regulares o extra, según umbrales diarios/semanales/mensuales
          (contadores por día / semana / mes, en orden cronológico).
       d. Reunir las reglas aplicables a cada tramo y combinar multiplicadores con la política.
       e. Importe = tarifa equivalente × minutos/60 × multiplicador final.
  5. Si el esquema es mensual: base fija (prorrateada si cambia la vigencia);
     los recargos suman solo el excedente: tarifa eq × minutos/60 × (m − 1).
  6. Si el esquema es por día: base = días trabajados × importe (recargos igual que arriba).
  7. Ausencias: aplicar la política (paga / no paga / descuenta) y marcar si cuenta como injustificada.
  8. Vacaciones y francos: costo según el modo configurado.
  9. Adicionales y beneficios: evaluar condiciones y sumar o explicar por qué no se aplicó.
 10. Descuentos y ajustes manuales.
 11. Provisiones y costo del empleador sobre la base configurada.
 12. Redondear por línea; sumar totales.
```

### 10.5 Casos borde que el motor debe cubrir

- Turno que cruza medianoche, cambio de mes y cruce entre tipos de día (sábado → domingo, hábil → feriado).
- Cambio de tarifa a mitad de período.
- Más de una regla aplicable al mismo minuto.
- Hora extra diaria y semanal a la vez (sin duplicar).
- Jornada abierta o sin salida (se excluye de la base real y se advierte).
- Persona sin tarifa vigente (advertencia, no cálculo inventado).
- Persona con dos sucursales en el mismo período.
- Ausencia sobre un franco o sobre un feriado.
- Vacaciones que cruzan fines de semana y feriados.
- Persona desactivada a mitad del período.
- Divisores en cero o nulos (validación).

### 10.6 Dónde corre

| Contexto                        | Dónde                                                                              | Qué datos usa                                              |
| ------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Cálculo oficial y snapshots     | **Edge Function `compute-costs`** (con el JWT del usuario; RLS aplicada)           | Datos del negocio con permiso `costs.read_all`             |
| Proyección en vivo (calendario) | **Navegador** (mismo paquete)                                                      | Turnos y reglas ya cargados por permisos del administrador |
| «Mi estimación»                 | **Edge Function `my-estimate`** (valida identidad; el empleado **no** envía su id) | Solo datos propios                                         |
| Reportes agregados              | SQL/RPC sobre `cost_lines`                                                         | Líneas del snapshot o de la corrida                        |

---

## 11. Modelo de datos (extracto ejecutable)

```sql
-- 0016_cost_enums.sql
create type pay_type as enum ('hourly','daily','monthly');
create type combination_policy as enum ('highest','stack','multiply');
create type pay_rule_kind as enum ('time_band','day_type','worked_rest_day','overtime');
create type pay_item_kind as enum ('bonus','benefit','deduction');
create type pay_item_calc as enum ('fixed_per_period','fixed_per_day_worked','fixed_per_shift','pct_of_base','per_hour_worked','manual');
create type cost_basis as enum ('planned','actual_all','actual_approved');
create type absence_effect as enum ('paid','unpaid','deduct');
create type manager_cost_visibility as enum ('none','totals','per_person');
create type employee_estimate_visibility as enum ('off','hours','total','breakdown');

-- 0017_cost_settings.sql
create table cost_settings (
  business_id uuid primary key references businesses(id),
  currency text not null default 'ARS',
  monthly_hours_divisor numeric(7,2) not null default 200 check (monthly_hours_divisor > 0),
  monthly_days_divisor numeric(5,2) not null default 30 check (monthly_days_divisor > 0),
  hours_per_day numeric(4,2) not null default 8 check (hours_per_day > 0),
  week_starts_on smallint not null default 1 check (week_starts_on between 0 and 6),
  saturday_starts_at time,                                  -- p. ej. 13:00 (opcional)
  combination combination_policy not null default 'highest',
  lateness_tolerance_min smallint not null default 10,
  require_overtime_authorization boolean not null default false,
  employer_cost_pct numeric(6,3) not null default 0,
  provision_sac_enabled boolean not null default false,
  provision_sac_divisor numeric(5,2),                       -- p. ej. 12
  provision_vacation_pct numeric(6,3),
  vacation_pay_mode text not null default 'scheduled_hours_x_rate'
     check (vacation_pay_mode in ('included_in_monthly','scheduled_hours_x_rate','average_daily_x_rate')),
  manager_visibility manager_cost_visibility not null default 'none',
  employee_visibility employee_estimate_visibility not null default 'off',
  updated_by uuid references auth.users(id),
  updated_at timestamptz not null default now()
);

-- 0018_compensation.sql  — esquema de pago con vigencias sin superposición
create table compensation_plans (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  pay_type pay_type not null,
  amount numeric(14,2) not null check (amount >= 0),
  hours_per_day numeric(4,2),                                -- override opcional
  valid_from date not null,
  valid_to date,                                             -- null = vigente
  reason text,
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now(),
  foreign key (business_id, employee_id) references employees (business_id, id),
  check (valid_to is null or valid_to >= valid_from),
  exclude using gist (employee_id with =, daterange(valid_from, coalesce(valid_to,'infinity'), '[]') with &&)
);

-- 0019_pay_rules.sql
create table pay_rules (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  name text not null,
  kind pay_rule_kind not null,
  params jsonb not null,           -- {"from":"22:00","to":"06:00"} | {"day":"sunday"} | {"basis":"daily","threshold_hours":8,"tier_from":0,"tier_to":2}
  multiplier numeric(6,3) not null check (multiplier >= 0),
  scope_type text not null default 'all' check (scope_type in ('all','position','department','branch','employee')),
  scope_id uuid,
  priority int not null default 0,
  valid_from date not null,
  valid_to date,
  active boolean not null default true,
  template_id uuid,                -- si se copió de una plantilla
  modified_from_template boolean not null default false,
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now()
);

-- 0020_pay_items.sql
create table pay_items (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  name text not null,
  kind pay_item_kind not null,
  calc pay_item_calc not null,
  amount numeric(14,2),
  pct numeric(6,3),
  conditions jsonb not null default '{}',   -- {"no_unjustified_absences":true,"max_late_count":2,"min_hours":120}
  include_in_cost boolean not null default true,
  scope_type text not null default 'all',
  scope_id uuid,
  valid_from date not null,
  valid_to date,
  active boolean not null default true
);
create table employee_pay_items (
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  pay_item_id uuid not null references pay_items(id),
  override_amount numeric(14,2),
  valid_from date not null,
  valid_to date,
  primary key (employee_id, pay_item_id, valid_from)
);
create table manual_adjustments (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  adjust_date date not null,
  label text not null,
  amount numeric(14,2) not null,          -- positivo suma, negativo resta
  reason text not null,
  created_by uuid not null references auth.users(id),
  created_at timestamptz not null default now()
);

-- 0021_absences.sql  — se extiende time_off_blocks (BE-602) y se agrega la política
alter table time_off_blocks
  add column category text,
  add column notified boolean,
  add column notified_at timestamptz,
  add column justified boolean,
  add column justified_by uuid references auth.users(id),
  add column justification_note text check (char_length(justification_note) <= 300);

create table absence_policies (
  business_id uuid not null references businesses(id),
  category text not null,
  notified boolean not null,
  justified boolean not null,
  effect absence_effect not null default 'unpaid',
  deduct_factor numeric(5,2) not null default 1,
  counts_as_unjustified boolean not null default false,
  primary key (business_id, category, notified, justified)
);

-- 0022_leave.sql
create table leave_entitlement_tiers (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  seniority_from_years numeric(4,1) not null,
  seniority_to_years numeric(4,1),
  days smallint not null check (days >= 0),
  valid_from date not null
);
create table leave_adjustments (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  employee_id uuid not null,
  year smallint not null,
  days numeric(5,1) not null,
  reason text not null,
  created_by uuid not null references auth.users(id),
  created_at timestamptz not null default now()
);

-- 0023_budgets_runs.sql
create table cost_budgets (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  scope_type text not null default 'business' check (scope_type in ('business','branch','department')),
  scope_id uuid,
  period_kind text not null check (period_kind in ('week','month')),
  amount numeric(14,2) not null check (amount >= 0),
  overtime_hours_limit numeric(7,2),
  valid_from date not null,
  valid_to date
);
create table cost_runs (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  period_start date not null,
  period_end date not null,
  basis cost_basis not null,
  engine_version text not null,
  settings_snapshot jsonb not null,
  rules_snapshot jsonb not null,
  status text not null default 'draft' check (status in ('draft','frozen','superseded')),
  closure_id uuid references period_closures(id),
  created_by uuid references auth.users(id),
  created_at timestamptz not null default now()
);
create table cost_lines (
  id bigint generated always as identity primary key,
  run_id uuid not null references cost_runs(id),
  business_id uuid not null,
  employee_id uuid not null,
  work_date date,
  component text not null check (component in ('base','surcharge','overtime','absence_paid','vacation','bonus','benefit','deduction','adjustment','provision','employer_cost')),
  description text not null,
  minutes int,
  rate numeric(14,4),
  multiplier numeric(6,3),
  amount numeric(14,2) not null,
  rule_id uuid,
  explain jsonb not null default '{}'      -- {"formula":"...","sources":{"shifts":[...],"sessions":[...]},"flags":["unauthorized_overtime"]}
);
create index cost_lines_idx on cost_lines (business_id, run_id, employee_id, work_date);

-- Frozen = inmodificable
create or replace function forbid_frozen_mutation() returns trigger language plpgsql as $$
begin
  if (select status from cost_runs where id = coalesce(new.run_id, old.run_id)) = 'frozen' then
    raise exception 'La corrida está congelada y no se puede modificar' using errcode = 'P0001';
  end if;
  return coalesce(new, old);
end $$;
create trigger cost_lines_frozen before update or delete on cost_lines
for each row execute function forbid_frozen_mutation();

-- 0024_cost_c3.sql (Tramo C3)
create table sales_entries (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  branch_id uuid,
  sale_date date not null,
  amount numeric(14,2) not null check (amount >= 0),
  source text not null default 'manual',
  created_by uuid references auth.users(id),
  unique (business_id, branch_id, sale_date)
);
create table staffing_targets (
  id uuid primary key default gen_random_uuid(),
  business_id uuid not null references businesses(id),
  branch_id uuid,
  department_id uuid,
  weekday smallint not null check (weekday between 0 and 6),
  from_time time not null,
  to_time time not null,
  min_staff smallint not null,
  ideal_staff smallint
);

-- 0025_rule_templates.sql (C2) — tabla global, solo lectura para clientes
create table rule_templates (
  id uuid primary key default gen_random_uuid(),
  key text not null,
  version int not null,
  name text not null,
  description text,
  sector text,
  payload jsonb not null,                -- reglas, políticas y tablas sugeridas
  source_refs jsonb not null,            -- fuentes oficiales y artículos
  valid_from date not null,
  valid_to date,
  reviewed_by text not null,             -- profesional que revisó
  reviewed_at date not null,
  status text not null default 'draft' check (status in ('draft','published','retired')),
  unique (key, version)
);
```

### 11.1 Seguridad por tabla (RLS)

```sql
alter table compensation_plans enable row level security;
create policy comp_select on compensation_plans for select using (has_perm(business_id,'compensation.read'));
create policy comp_write  on compensation_plans for all
  using (has_perm(business_id,'compensation.write')) with check (has_perm(business_id,'compensation.write'));

alter table cost_lines enable row level security;
create policy lines_select on cost_lines for select using (has_perm(business_id,'costs.read_all'));
-- el empleado NO lee cost_lines: usa la Edge Function my-estimate
-- idem para pay_rules, pay_items, absence_policies, cost_settings, cost_budgets (solo lectura admin/encargado según configuración)
```

Reglas:

- **Deny por defecto** y test automático de que toda tabla nueva de costos tiene RLS.
- Las tablas de remuneración **no** entran en `team_directory` ni en vistas que vean empleados.
- `rule_templates` es **solo lectura** para usuarios autenticados.

---

## 12. API, funciones y contratos

| Función                                             | Tipo                    | Permiso                                | Qué hace                                                |
| --------------------------------------------------- | ----------------------- | -------------------------------------- | ------------------------------------------------------- |
| `set_compensation_plan(...)`                        | RPC                     | `compensation.write`                   | Crea nueva vigencia y cierra la anterior; audita        |
| `upsert_pay_rule(...)` / `deactivate_pay_rule(...)` | RPC                     | `pay_rules.write`                      | Gestiona reglas con validación de parámetros            |
| `preview_rule(rule, sample)`                        | RPC                     | `pay_rules.write`                      | Muestra el efecto de una regla sobre un ejemplo         |
| `upsert_pay_item(...)` / `assign_pay_item(...)`     | RPC                     | `compensation.write`                   | Adicionales, beneficios y descuentos                    |
| `add_manual_adjustment(...)`                        | RPC                     | `compensation.write`                   | Ajuste con motivo obligatorio                           |
| `classify_absence(...)`                             | RPC                     | `absences.classify`                    | Categoría, avisó, justificada, nota; aplica la política |
| `list_unclassified_absences(...)`                   | RPC                     | `absences.classify`                    | Turnos publicados sin marcación ni bloque               |
| `compute-costs`                                     | Edge Function           | `costs.read_all`                       | Cálculo oficial de un período y base                    |
| `project_schedule_cost(...)`                        | Edge Function / cliente | `costs.read_all` o `costs.read_totals` | Proyección del horario y comparación con presupuesto    |
| `compare_scenarios(...)`                            | Edge Function           | `costs.read_all`                       | Diferencias entre dos versiones de semana               |
| `my-estimate`                                       | Edge Function           | `self.estimate`                        | Estimación del propio empleado según la visibilidad     |
| `bulk_update_rates(preview, apply)`                 | RPC                     | `compensation.write`                   | Actualización masiva con vista previa                   |
| `import_rates(dry_run)`                             | RPC                     | `compensation.write`                   | Importación CSV                                         |
| `freeze_costs(closure_id)`                          | Interna                 | `periods.close`                        | Congela el cálculo al cerrar el período                 |
| `cost_report(...)`                                  | RPC                     | `costs.read_all`                       | Reportes agregados                                      |
| `export-costs-csv`                                  | Edge Function           | `costs.export`                         | CSV seguro y auditado                                   |
| `apply_rule_template(...)`                          | RPC                     | `pay_rules.write`                      | Copia una plantilla al negocio (editable)               |

**Códigos de error nuevos:** `NO_RATE` (persona sin tarifa vigente), `RATE_OVERLAP` (vigencias superpuestas), `RULE_INVALID` (parámetros inválidos), `COSTS_HIDDEN` (sin permiso de visibilidad), `RUN_FROZEN` (corrida congelada), `FEATURE_DISABLED` (plan sin Costos).

---

## 13. Seguridad y auditoría

| Tema               | Control                                                                                           |
| ------------------ | ------------------------------------------------------------------------------------------------- |
| Acceso a tarifas   | RLS con permiso propio; deny por defecto; test en CI                                              |
| Empleado           | Nunca lee tablas de costos; solo `my-estimate`, que deriva la identidad del JWT                   |
| Encargado          | Según configuración (`none` por defecto)                                                          |
| Cambios            | `audit_logs` para tarifas, reglas, políticas, ajustes y visibilidad, con antes/después y motivo   |
| Exportaciones      | Auditadas (quién, cuándo, filtros); escape de fórmulas                                            |
| Congelado          | Trigger que impide modificar líneas de corridas congeladas                                        |
| Edge Functions     | Validan JWT y permiso; no confían en `business_id` ni `employee_id` enviados; no loguean importes |
| Logs               | Sin importes ni datos personales                                                                  |
| Backups            | Cifrados; incluyen tablas de costos                                                               |
| Entorno de pruebas | Solo datos ficticios                                                                              |

**Tests de seguridad específicos (pgTAP / E2E):**

1. Un empleado no puede leer `compensation_plans` ni `cost_lines`.
2. Un encargado con visibilidad `none` no obtiene montos por ninguna ruta (tabla, RPC ni Edge Function).
3. Un usuario del negocio A no obtiene costos del negocio B.
4. `my-estimate` ignora un `employee_id` enviado en el cuerpo.
5. Una corrida congelada no se puede modificar.
6. La exportación CSV escapa `=`, `+`, `-`, `@`.

---

## 14. Marco legal, límites y plantillas

> Esta sección es una guía de producto. **No es asesoramiento jurídico, contable ni laboral.** Nada de lo laboral está verificado en este paquete.

### 14.1 Límites del módulo

1. **No es liquidación ni recibo.** Todo monto es una **estimación de gestión**.
2. **No determina obligaciones legales:** cuándo corresponde pagar, cuánto, ni si una ausencia es justificada.
3. **No registra ni califica la situación registral** de nadie. No existe un campo, un modo ni un plan que lo haga.
4. **No oculta ni borra información:** tarifas, reglas y clasificaciones tienen historial; los registros de asistencia son inmutables.
5. **No presenta valores legales por defecto:** los porcentajes los define el negocio o una plantilla revisada.
6. **No ofrece funciones pensadas para evitar obligaciones laborales.**

### 14.2 Plantillas de reglas (opcionales, C2)

| Aspecto                | Regla                                                                                             |
| ---------------------- | ------------------------------------------------------------------------------------------------- |
| **Qué son**            | Conjuntos de reglas, políticas y tablas propuestas por rubro o convenio                           |
| **Quién las crea**     | Un profesional habilitado, con revisión por escrito                                               |
| **Datos obligatorios** | Fuente oficial, artículo o sección, vigencia, ámbito, revisor, fecha de revisión, versión         |
| **Cómo se usan**       | El negocio **copia** la plantilla; la copia es **suya y editable** y queda marcada si se modifica |
| **Actualizaciones**    | Cuando hay una nueva versión se **avisa** y se muestran las diferencias; **nunca se aplica sola** |
| **Sin plantilla**      | El negocio carga sus reglas a mano; el producto funciona igual                                    |
| **Responsabilidad**    | Del negocio, con su contador o abogado. NEXO lo informa en cada pantalla                          |

### 14.3 Textos obligatorios

| Dónde                      | Texto                                                                                                                                                           |
| -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Toda pantalla con importes | **Estimación.** No es un recibo de sueldo ni una liquidación.                                                                                                   |
| Reportes y exportaciones   | Estimación de gestión calculada con las reglas configuradas por el negocio (versión del motor X, fecha). No constituye liquidación de haberes ni asesoramiento. |
| «Mi estimación»            | Estimación calculada con los datos cargados. Puede diferir de tu recibo. Consultalo con tu empleador.                                                           |
| Al crear un descuento      | Revisá con tu contador o abogado los límites aplicables a descuentos sobre remuneraciones.                                                                      |
| Al crear reglas de pago    | Los valores los define tu negocio. NEXO no determina qué corresponde pagar.                                                                                     |

### 14.4 Consultas a profesionales (específicas de Costos)

**Abogado/a laboralista**

1. ¿Qué afirmaciones podemos hacer del módulo sin que se interprete como liquidación o asesoramiento?
2. ¿Qué límites hay a descuentos y a la forma de comunicar la estimación al empleado?
3. ¿Qué datos de la ficha pueden usarse para calcular antigüedad y vacaciones?
4. Trabajadores menores de edad y regímenes especiales: ¿qué reglas no debemos asumir?
5. Para plantillas: qué fuentes y qué nivel de revisión se necesitan antes de publicarlas, y con qué vigencia.
6. Redacción de los textos de la sección 14.3 y de los contratos.

**Contador/a**

1. Divisores mensuales y diarios habituales por rubro y cómo se documentan.
2. Cómo deben presentarse las provisiones (aguinaldo, vacaciones) para que sirvan al cierre.
3. Formato del **reporte para el contador** que le resulte útil.
4. Tratamiento de propinas y beneficios no remunerativos en la estimación (solo informativo).

**Abogado/a de datos personales**

1. Tratamiento de datos de remuneración de empleados de clientes: roles, contrato de tratamiento y retención.
2. Obligación de informar a los empleados cuando el negocio habilita «Mi estimación».
3. Registro de accesos y exportaciones.

### 14.5 Riesgo de uso indebido

NEXO puede ser usado por negocios con situaciones laborales irregulares. **El producto no distingue ni condiciona**, pero **tampoco debe facilitar la ocultación**: no hay borrado de asistencia, no hay modo sin historial, y la comunicación comercial **no** menciona ni sugiere informalidad. Ante señales de uso para ocultar información se aplican los términos del servicio (a redactar con un profesional).

---

## 15. Casos de prueba dorados (motor)

El conjunto mínimo para dar por bueno el motor. Cada caso tiene entradas, salida esperada y se corre en CI.

| ID   | Caso                                          | Verifica                                         |
| ---- | --------------------------------------------- | ------------------------------------------------ |
| G-01 | Por hora, 8 h hábil, sin reglas               | Base = horas × tarifa                            |
| G-02 | Por hora, 10 h con extra diaria de 2 tramos   | Ejemplo A (miércoles)                            |
| G-03 | Domingo ×2                                    | Recargo de tipo de día                           |
| G-04 | Ejemplo A completo                            | Total $275.000; efectivo $5.729,17               |
| G-05 | Domingo de 10 h con política **mayor**        | $100.000                                         |
| G-06 | Domingo de 10 h con política **sumar**        | $105.000                                         |
| G-07 | Domingo de 10 h con política **multiplicar**  | $110.000                                         |
| G-08 | Nocturno 22:00–06:00 (cruza medianoche)       | Dos segmentos, un solo turno                     |
| G-09 | Nocturno que cruza de sábado a domingo        | Tipo de día por segmento                         |
| G-10 | Turno que cruza a feriado                     | Solo el segmento feriado recibe el multiplicador |
| G-11 | Sábado desde 13:00                            | Corte horario del sábado                         |
| G-12 | Franco trabajado                              | Prioridad sobre domingo y sábado                 |
| G-13 | Mensual con divisor 200                       | Tarifa equivalente $6.000                        |
| G-14 | Ejemplo B completo                            | $1.400.400 y $1.503.600 con provisión            |
| G-15 | Mensual con cambio de vigencia a mitad de mes | Prorrateo por días                               |
| G-16 | Por día con recargos                          | Horas por día configurable                       |
| G-17 | Extra semanal                                 | Contador semanal con semana lunes–domingo        |
| G-18 | Extra diaria + semanal                        | Sin contar dos veces la misma hora               |
| G-19 | Extra sin autorizar                           | Línea marcada «Sin autorizar»                    |
| G-20 | Ausencia: 4 casos del ejemplo C               | Política y presentismo                           |
| G-21 | Mensual con falta injustificada               | Descuento $40.000                                |
| G-22 | Adicional con condición no cumplida           | No se aplica y se explica                        |
| G-23 | Beneficio por día trabajado                   | Cuenta días con ≥ 1 h                            |
| G-24 | Vacaciones por hora (ejemplo F)               | $200.000                                         |
| G-25 | Vacaciones en mensual                         | Sin costo adicional                              |
| G-26 | Persona sin tarifa                            | Advertencia `NO_RATE`, sin importe inventado     |
| G-27 | Jornada abierta en base real                  | Excluida con advertencia                         |
| G-28 | Redondeo por línea                            | Mitad hacia arriba; total = suma de líneas       |
| G-29 | Mismo resultado en servidor y cliente         | Determinismo del paquete                         |
| G-30 | Cambio de zona horaria del negocio            | Cortes por día local correctos                   |
| G-31 | Persona con dos sucursales                    | Totales por sucursal correctos                   |
| G-32 | Proyección del ejemplo D                      | $1.275.000 y desvío +6,25 %                      |
| G-33 | Planificado vs. real del ejemplo E            | Desvío +$43.500 y causas                         |
| G-34 | Reproducibilidad                              | Mismo input + `engine_version` = mismo output    |

**Casos de sistema:** congelado al cerrar, reapertura con nueva versión, exportación con escape, `my-estimate` con distintos niveles de visibilidad, y E2E de los flujos principales.

---

## 16. Métricas del módulo

| Métrica                           | Definición                                                                            |
| --------------------------------- | ------------------------------------------------------------------------------------- |
| Activación de Costos              | Negocios con tarifas cargadas para ≥ 80 % del equipo y primer costo calculado         |
| Uso semanal                       | Negocios que abren Costos o ven el costo en el calendario al menos una vez por semana |
| Cobertura de tarifas              | % de personas activas con tarifa vigente                                              |
| Costo visto antes de publicar     | % de semanas publicadas con proyección consultada                                     |
| Desvío medio planificado vs. real | Promedio del desvío porcentual                                                        |
| Ausencias clasificadas a tiempo   | % clasificadas dentro de las 48 h                                                     |
| Adopción de «Mi estimación»       | % de empleados que la abren (en negocios que la habilitan)                            |
| Valor percibido                   | Entrevistas: «¿Qué decidiste distinto gracias al costo?»                              |
| Reemplazo de Excel                | Negocios que dejaron de usar su planilla de costos                                    |

---

## 17. Riesgos y mitigaciones

| #    | Riesgo                                                         | P   | I   | Mitigación                                                                                                     |
| ---- | -------------------------------------------------------------- | --- | --- | -------------------------------------------------------------------------------------------------------------- |
| C-1  | Se confunde la estimación con una liquidación                  | 3   | 5   | Rótulo permanente, textos legales, sin recibos, comunicación cuidada                                           |
| C-2  | Reglas mal configuradas por el cliente generan costos erróneos | 4   | 4   | Explicación línea por línea, vista previa de reglas, plantillas revisadas, advertencias                        |
| C-3  | Datos de remuneración filtrados                                | 2   | 5   | RLS dedicada, tests, `my-estimate`, auditoría                                                                  |
| C-4  | Reglas legales cambian                                         | 4   | 4   | Reglas **configurables**, plantillas versionadas con fuente y vigencia, avisos, sin valores fijos en el código |
| C-5  | El motor es complejo y tiene bugs                              | 3   | 5   | Paquete puro, casos dorados, determinismo, pruebas cliente/servidor                                            |
| C-6  | Uso para ocultar o encubrir información                        | 2   | 5   | Sin borrado, historial, comunicación y términos                                                                |
| C-7  | Conflicto entre empleador y empleado por el comprobante        | 3   | 3   | Visibilidad controlada por el negocio, rótulos, textos                                                         |
| C-8  | Inflación: tarifas desactualizadas                             | 4   | 3   | Actualización masiva, vigencias, alertas de tarifas viejas                                                     |
| C-9  | Alcance enorme para una sola persona                           | 4   | 4   | Tramos C1–C3, palancas para recortar                                                                           |
| C-10 | Información poco confiable (horas pendientes)                  | 3   | 3   | Bases de cálculo explícitas, cierre con snapshot                                                               |
| C-11 | Descuentos improcedentes                                       | 3   | 4   | Sin descuentos por defecto, advertencia y revisión profesional                                                 |
| C-12 | El dueño espera «liquidar» y se frustra                        | 3   | 3   | Mensaje claro en ventas y onboarding; reporte para el contador                                                 |

---

## 18. Decisiones y preguntas abiertas

### 18.1 Decisiones propuestas

| ID      | Decisión                                                                                                                    |
| ------- | --------------------------------------------------------------------------------------------------------------------------- |
| DEC-021 | Costos entra al producto como **módulo central** (Tramos C1–C3)                                                             |
| DEC-022 | Motor **neutro y configurable**; sin modo «sin reglas» ni «con leyes»; **plantillas opcionales** revisadas profesionalmente |
| DEC-023 | Motor en **TypeScript puro**, compartido por servidor y navegador, con casos dorados                                        |
| DEC-024 | Política de combinación por defecto: **el mayor** **[VALIDAR RR. HH.]**                                                     |
| DEC-025 | Visibilidad por defecto: encargados `none`, empleados `off`                                                                 |
| DEC-026 | Vacaciones: **saldos informativos** (reemplaza DEC-003)                                                                     |
| DEC-027 | Tolerancia de llegada tarde **solo para indicadores y condiciones**; no altera horas                                        |
| DEC-028 | Orden de entrega: **A → C1 → B → C2 → C3**                                                                                  |
| DEC-029 | Moneda ARS por defecto, 2 decimales, redondeo por línea                                                                     |
| DEC-030 | Provisiones y costo del empleador: **porcentajes configurables sin valores legales por defecto**                            |

### 18.2 Preguntas para la Lic. en RR. HH.

1. ¿Qué **conceptos de pago** usa de verdad el rubro elegido (extras, nocturno, adicionales, propinas, comisiones)?
2. ¿Cómo se **pactan** las horas extra y quién las autoriza?
3. ¿Qué **categorías de ausencia** reales hay y cómo las tratan los negocios?
4. ¿Qué **tablas de antigüedad** de vacaciones usan?
5. ¿Qué **divisores** (horas por mes, días por mes) se acostumbran?
6. ¿Es común pagar **por hora, por día o mensual** en cada puesto?
7. ¿Cómo se trata el **franco trabajado** y el **feriado trabajado**?
8. ¿Qué datos del **costo del empleador** quieren ver los dueños?
9. ¿Los dueños querrían que el **empleado vea** su estimación? ¿Qué nivel?
10. ¿Qué **reportes** necesita el contador del negocio?

---

## 19. Plan de entrega

| Tramo  | Contenido                      | Estimación (backlog)                    |
| ------ | ------------------------------ | --------------------------------------- |
| **C1** | Costos esenciales              | Ver `07_BACKLOG_GENERAL.md` y `08`/`09` |
| **C2** | Costos que hacen la diferencia | Ver ídem                                |
| **C3** | Gestión avanzada               | Ver ídem                                |

**Dependencias:** C1 requiere el Tramo A completo (equipo, horarios, asistencia, cierre de asistencia básico) y los bloques de franco/ausencia/vacaciones (BE-602) más los feriados. C2 requiere el cierre de período (BE-803).

**Historias:** `BE-11xx` (backend) y `FE-11xx` (frontend), con criterios de aceptación y estimaciones, en `09_BACKLOG_BACKEND.md` y `08_BACKLOG_FRONTEND.md`.

**Validación con el piloto:** antes de construir C2, comprobar con 2 a 3 negocios que **C1 les resulta útil** y que **cargarían tarifas reales**. Si el rubro no quiere cargar tarifas, el módulo debe repensarse.

---

## 20. Textos del módulo (microcopy)

| Contexto                | Texto                                                                                        |
| ----------------------- | -------------------------------------------------------------------------------------------- |
| Título                  | Costos                                                                                       |
| Rótulo                  | Estimación                                                                                   |
| Aviso permanente        | Estimación. No es un recibo de sueldo ni una liquidación.                                    |
| Sin tarifa              | Falta cargar la tarifa de Ana. Sin tarifa no podemos estimar su costo.                       |
| Costo del mes           | Costo estimado del mes                                                                       |
| Proyección              | Si seguís con el horario publicado, el mes cierra en $4.250.000 (estimación).                |
| Costo efectivo          | Costo por hora trabajada                                                                     |
| Horas extra             | Horas extra proyectadas: 30 h ($150.000)                                                     |
| Presupuesto             | Estás $75.000 (6,25 %) por encima del presupuesto semanal.                                   |
| Persona cerca del tope  | Ana proyecta 46 h esta semana.                                                               |
| Ausencia por clasificar | Ana no tiene marcación el jueves. ¿Qué pasó?                                                 |
| Descuento (advertencia) | Revisá con tu contador o abogado los límites aplicables a descuentos.                        |
| Regla nueva             | Los valores los define tu negocio. NEXO no determina qué corresponde pagar.                  |
| Línea no aplicada       | No se aplicó el presentismo: tuvo 1 falta injustificada.                                     |
| Mi estimación           | Esto es una estimación con los datos cargados. Puede diferir de tu recibo.                   |
| Estimación apagada      | Tu negocio no habilitó esta función.                                                         |
| Congelado               | Costos del período cerrados el 31/03. Reabrí el período para recalcular.                     |
| Plantilla nueva         | Hay una nueva versión de la plantilla «Gastronomía». Revisá los cambios antes de aplicarlos. |

> Aviso final: este documento es una base de producto y gestión. No es asesoramiento jurídico, contable ni laboral. Las reglas laborales, los divisores, los multiplicadores, las políticas de ausencias y las tablas de vacaciones deben ser definidos por el negocio con su contador o abogado.
