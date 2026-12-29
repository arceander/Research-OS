# Research-OS — Registro de decisiones

**Línea base:** 2026-12-29 · Master Plan v0.1.

Este archivo es el registro vigente. Las decisiones D-001 a D-014 fueron consensuadas y aprobadas por el mantenedor el 29 de diciembre de 2026. La selección concreta de licencia y las decisiones de fundamentación se aprobaron posteriormente el mismo día; se registran abajo. El Master Plan conserva la fotografía de aprobación. D-011 aprueba investigar y diseñar el requisito, no afirma una capacidad de desidentificación ya desarrollada.

| ID | Decisión | Estado |
|---|---|---|
| D-001 | Un repositorio público central contiene exclusivamente el estándar, sus herramientas, documentación y ejemplos sintéticos. | Aprobada. |
| D-002 | Cada investigación se desarrolla en un repositorio independiente, sin catálogo obligatorio ni sincronización con el estándar. | Aprobada. |
| D-003 | GitHub es la infraestructura de referencia inicial; los formatos y protocolos serán portables y agnósticos respecto del proveedor de IA. | Aprobada. |
| D-004 | Investigadores individuales y pequeños equipos son la audiencia inicial, con diseño universal. | Aprobada. |
| D-005 | La versión del estándar utilizada se declara al inicializar cada instancia y se conserva durante toda la investigación por defecto. No hay migraciones automáticas. | Aprobada. |
| D-006 | La migración voluntaria es excepcional: requiere decisión humana, revisión de impacto, copia de seguridad, trazabilidad y registro de las versiones anterior y posterior. | Aprobada. |
| D-007 | Desarrollo en español; traducción al inglés tras la primera prueba funcional. | Aprobada. |
| D-008 | Desarrollo incremental, modular y con validación en cada fase; evitar sobreingeniería. | Aprobada. |
| D-009 | Asistentes con autonomía operativa limitada por permisos explícitos; decisiones científicas consolidadas, acciones destructivas, publicación y cambios de acceso requieren aprobación humana. | Aprobada. |
| D-010 | Instancias privadas por defecto; no almacenar en GitHub datos personales, pseudonimizados, sensibles ni secretos por defecto. | Aprobada. |
| D-011 | Incorporar una capacidad de minimización, detección y desidentificación de evidencias, con control humano y evaluación futura. | Aprobada. |
| D-012 | Desarrollar inicialmente módulos de literatura, diseño, investigación cuantitativa, cualitativa, mixta y publicación. | Aprobada. |
| D-013 | Documentar el diseño y los resultados de validación para una eventual publicación científica. | Aprobada. |
| D-014 | Licencia abierta como orientación; la elección concreta se realizará antes de distribuir formalmente el estándar. | Aprobada; concretada por D-015. |
| D-015 | CC BY 4.0 para especificación/documentación original; Apache-2.0 para código, scripts y herramientas originales. | Aprobada por el mantenedor, 2026-12-29. |
| D-016 | Core documental mínimo, integración por referencias y módulos opcionales. Los requisitos candidatos de fundamentación orientan la Specification; su redacción normativa se revisará en fase 2. | Aprobada por el mantenedor, 2026-12-29. |
| D-017 | Design Science Research (DSR) como metodología de desarrollo y evaluación del estándar. | Aprobada por el mantenedor, 2026-12-29. |
| D-018 | Specification v0.1 (0.1.0): requisitos RO-001–RO-020, contratos C-01–C-06, estados, dependencias, versionado adaptado y conformidad. | Aprobada por el mantenedor, 2026-12-29. |

## Decisiones pendientes de la fase de fundamentación y diseño

| ID | Cuestión | Estado / momento |
|---|---|---|
| P-001 | Identificar soluciones y estándares de referencia y sus criterios de comparación. | Resuelta; revisión documental y Fase 1 aprobadas. |
| P-002 | Seleccionar licencia para documentación y herramientas. | Resuelta por D-015. |
| P-003 | Determinar contratos, rutas, esquemas e identificadores del Core y módulos. | Contratos lógicos aprobados (D-018); rutas y esquema del perfil Core sintético propuestos (P-009); contratos físicos del perfil sintético aprobados (D-022/D-023); generalización y validación integral pendientes. |
| P-004 | Definir mecanismos de desidentificación, verificación humana y controles preventivos. | Flujo de P-010 aprobado (D-020); detección/preparación sintética local. Validación efectiva pendiente (fase 8 y antes de uso real). |
| P-005 | Comprobar interoperabilidad, concurrencia, autonomía y límites de conectores. | Revisión documental y lectura por un conector realizadas; pruebas iniciales de concurrencia Git local y permisos/continuidad simulados documentadas; pruebas remotas y entre IA pendientes (Fase 8). |
| P-006 | Determinar enfoque de evaluación científica y criterios cuantitativos de éxito. | DSR aprobada (D-017); FEDS como marco candidato; criterios de V-11/V-12 aprobados por D-028, evidencia integral y diseño de evaluación posterior pendientes (Fases 8 y 10). |

## Resolución de fundamentación (2026-12-29)

[FOUNDATION.md](FOUNDATION.md) registra la justificación, alternativas, consecuencias y fuentes de las siguientes propuestas; con las resoluciones posteriores consignadas a continuación:

| ID | Propuesta | Estado |
|---|---|---|
| P-007 | Validar Core documental mínimo, integración por referencias y los 14 requisitos candidatos F1-R01–F1-R14; mantener las herramientas especializadas y los adaptadores avanzados fuera del MVP. | Resuelta por D-016; requisitos normativos aprobados por D-018. |

**Aprobaciones (29-12-2026):** el mantenedor validó expresamente las tres recomendaciones presentadas al finalizar la fundamentación y autorizó iniciar fase 2. Evidencia: confirmación del mantenedor e integración del [PR #1](https://github.com/arceander/Research-OS/pull/1).

- **D-015 (resuelve P-002):** CC BY 4.0 + Apache-2.0 frente a CC BY-SA/MIT/GPL; favorece reutilización documentada y compatibilidad permisiva. Alcance y exclusiones en [LICENSE](../LICENSE). Solo se conceden derechos que el proyecto pueda licenciar; verificar titularidad de aportaciones y materiales de terceros antes de incorporarlos. Las instancias científicas conservan su propio régimen de derechos y datos.
- **D-016 (resuelve P-007):** se acepta el Core documental frente a plataforma centralizada o documentos sin contrato; reduce dependencia y mantenimiento. No implica aprobar rutas concretas ni afirmar conformidad.
- **D-017 (resuelve la parte metodológica de P-006):** se elige DSR frente a evaluación exclusiva de usabilidad o DBR como metodología general; FEDS es un marco de evaluación candidato, no protocolo final aprobado. Medidas, umbrales, evaluación con participantes y revisión ética permanecen pendientes según el plan.

## Propuesta de especificación (2026-12-29)

| ID | Propuesta | Estado |
|---|---|---|
| P-008 | Aprobar [Specification v0.1](../specification/SPECIFICATION.md): 20 requisitos RO-001–RO-020, seis contratos lógicos C-01–C-06, estados de decisión/verificación, extensión y dependencias, versionado MAJOR.MINOR.PATCH adaptado y criterios de conformidad sin dispensa de controles críticos. | Resuelta por D-018; especificación 0.1.0 aprobada. |

P-008 concreta la arquitectura D-016 y los candidatos F1-R01–F1-R14, sin cambiar las decisiones fundacionales. Alternativas: definir rutas y esquemas ahora (prematuro antes de validar contratos) o posponer criterios de conformidad (complicaría trazabilidad). La propuesta conserva el Core mínimo, exige versiones fijadas y deja los esquemas físicos para fase 3; no acredita ninguna implementación.

**D-018 (resuelve P-008):** el mantenedor aprobó la especificación y autorizó proseguir el 2026-12-29. Evidencia: confirmación expresa e integración del [PR #2](https://github.com/arceander/Research-OS/pull/2). Se fija la versión de especificación aprobada 0.1.0; no es una release funcional. La materialización física y las pruebas se desarrollan en fases posteriores.

## Propuesta de Core (2026-12-29)

| ID | Propuesta | Estado |
|---|---|---|
| P-009 | Materializar C-01–C-06 con entrada Markdown, manifiesto JSON con índice/gobernanza y tres registros JSON separados (estado, decisiones, evidencias); esquema JSON Schema y utilidades locales de solo lectura y validación, caso sintético sin módulos ni acceso real. | Implementada como prototipo 0.1.0-draft.1; 26 pruebas locales superadas; resuelta por D-019. |

P-009 compara Markdown puro, JSON puro e híbrido; recomienda el híbrido por legibilidad y validación. Véanse [Core](../core/README.md) y [evidencia local](CORE_TEST_REPORT.md). La estructura física no es todavía una plantilla para proyectos reales ni una prueba de seguridad. Antes de fase 6 deben comprobarse generalización de perfiles, permisos efectivos, concurrencia, tratamiento de datos y compatibilidad de módulos. No altera D-018 ni exige Python para la consulta humana.

**D-019 (resuelve P-009; 2026-12-29):** el mantenedor confirmó explícitamente la validación del Core y la autorización para continuar la fase 4. Se aprueba el perfil híbrido y alcance del prototipo 0.1.0-draft.1, sin renombrar la revisión ensayada ni afirmar conformidad. Evidencia: confirmación del mantenedor e integración del [PR #3](https://github.com/arceander/Research-OS/pull/3). Se mantienen las limitaciones del informe y las pruebas efectivas pendientes; no es plantilla de uso real ni release.

## Propuestas de protocolos (2026-12-29)

| ID | Propuesta | Estado |
|---|---|---|
| P-010 | Aprobar [Security Protocol v0.1](../protocols/SECURITY_PROTOCOL.md): clasificación por dato/destino, bloqueo por defecto e intersección de política y permiso efectivo, preparación de evidencias antes de transferencia, revisión humana apropiada, separación de almacenes, incidentes, retención y recuperación. | 0.1.0-draft.1 aprobada como protocolo por D-020. |
| P-011 | Aprobar [Agent Protocol v0.1](../protocols/AGENT_PROTOCOL.md): capacidades no equivalen a permisos, recuperación selectiva, aprobaciones críticas vinculadas a actor/cambio/revisión/destino y consumo único, precondición atómica, traspaso por fuentes canónicas, control de contribuciones. | 0.1.0-draft.1 aprobada como protocolo por D-021. |

**Alternativas y justificación:** diseño solo declarativo (poca complejidad, no controla un conector), puerta de mediación central obligatoria (mayor control pero dependencia/operación prematuras), o protocolos portables con laboratorio mínimo y comprobación de controles efectivos por infraestructura. Se recomienda la tercera: no duplicar políticas/credenciales, preferir permisos nativos y áreas separadas donde falte granularidad; si no hay precondición o control efectivo, abstenerse/operar en propuesta local. No convertir una simulación ni política en autorización real. Revisión humana proporcional al riesgo; evitar confirmaciones críticas redundantes para avance ordinario dentro de permiso. Se mantienen D-009–D-011 y D-019; no se modifican contratos de Specification ni Core. 

**Evidencia:** [informe de fase 4](PROTOCOL_TEST_REPORT.md): 36 pruebas nuevas y 26 regresiones superadas. P-004/P-005 tienen evidencia inicial, no han sido resueltas completamente. Detección/preparación de marcadores ficticios, permisos y aprobación simulados, CAS Git local, restauración de Core en otro directorio. Pendientes: verificación de políticas reales, múltiples asistentes y datos/formatos, evaluación de falsos negativos, recuperación de almacenes externos; no conformidad ni autorización de uso real. El mantenedor ha aprobado ambos protocolos; solicita detener el desarrollo antes de fase 5 para retomarlo en una nueva conversación.

**D-020 (resuelve P-010; 2026-12-29):** el mantenedor aprobó explícitamente Security Protocol v0.1, su enfoque de clasificación por destino, mínimo privilegio y separación de almacenes. Se conserva la revisión 0.1.0-draft.1 aprobada, sin afirmar conformidad ni autorización de uso real. P-004 continúa pendiente de validación efectiva.

**D-021 (resuelve P-011; 2026-12-29):** el mantenedor aprobó explícitamente Agent Protocol v0.1, con autonomía delimitada, supervisión humana de acciones críticas, concurrencia y traspaso mediante fuentes canónicas. Se conserva la revisión 0.1.0-draft.1 aprobada, sin certificar interoperabilidad o permisos efectivos. P-005 continúa pendiente de pruebas remotas y entre asistentes.

Evidencia de D-020/D-021: confirmación expresa del mantenedor de aprobación y pausa antes de la siguiente fase e integración del [PR #4](https://github.com/arceander/Research-OS/pull/4). Se cierra fase 4 en el alcance sintético demostrado; 62/62 pruebas registradas. Fase 5 queda como próximo incremento, **no iniciada** hasta nueva instrucción. No se declara una release funcional.

## Propuestas de módulos (2026-12-29)

| ID | Propuesta | Estado |
|---|---|---|
| P-012 | Aprobar [contrato común de módulo y perfil](../modules/README.md) 0.1.0-draft.1: extensiones declarativas, autoridades aisladas, contrato congelado con huella, decisiones Core para ciclo de vida y comparación de instantáneas; preservar esquema del Core original. | Resuelta por D-022. |
| P-013 | Aprobar seis primeros módulos (D-012); cinco independientes y Mixed Methods dependiente de Quantitative y Qualitative en esta revisión; registros estructurados por tipo y enlaces a decisiones/evidencias. | Resuelta por D-023. |

Alternativas: carpetas sin contrato, plugins ejecutables o contrato declarativo. Se recomienda la última por portabilidad, mínima carga y menor superficie de ejecución. La dependencia mixta obligatoria facilita probar integración en esta primera revisión; no prescribe un diseño científico universal. El perfil admite retiro sin borrado automático, y bloquea dependientes activos; no modifica versiones ni permisos. El contrato común puede evolucionar previa revisión; Custom y migraciones quedan fuera de este laboratorio. P-003 se concreta en el alcance físico sintético aprobado; la generalización sigue abierta.

Evidencia: [informe](MODULE_TEST_REPORT.md), 39 pruebas nuevas + 62 regresiones. Perfil sintético, no certificación, autorización de tratamiento ni prueba de herramientas científicas; fases 6 y 8 posteriores. El mantenedor ha aprobado expresamente ambas propuestas y solicitado integrarlas en main, dejando la fase 6 para una nueva conversación.

**D-022 (resuelve P-012; 2026-12-29):** el mantenedor aprueba el contrato común declarativo y el perfil de extensión 0.1.0-draft.1, con autoridades aisladas, versiones fijadas, huella de contrato, decisiones Core para ciclo de vida y comparación de instantáneas. Se conserva el esquema original y la revisión ensayada; no implica conformidad o autorización de uso real.

**D-023 (resuelve P-013; 2026-12-29):** el mantenedor aprueba seis módulos opcionales y combinables; cinco independientes y Mixed Methods dependiente de Quantitative y Qualitative en esta revisión inicial. No impone un diseño metodológico universal. Se mantienen los límites del laboratorio.

Evidencia de D-022/D-023: aprobación expresa del mantenedor e instrucción de integración del [PR #5](https://github.com/arceander/Research-OS/pull/5); [informe de pruebas](MODULE_TEST_REPORT.md), 101/101 pruebas superadas en la revisión probada. Fase 5 cerrada en alcance sintético; fase 6 no iniciada hasta nueva instrucción. No se publica release.

## Procedimiento de evolución

Para una nueva decisión, registrar ID, fecha, propuesta, alternativas y justificación, efectos, estado, aprobador cuando conste, referencia a evidencia y decisión que sustituye si procede. Conservar decisiones anteriores como sustituidas en lugar de borrarlas. No marcar aprobación ni validación sin evidencia. Las decisiones históricas no se modifican silenciosamente.

Si un cambio afecta al alcance fundacional, requiere aprobación y revisión de los documentos relacionados. Las decisiones meramente operativas y reversibles se documentan cuando aporten trazabilidad. No registrar información privada en este repositorio público.

## Fase 6 — decisiones aprobadas (2026-12-29)

| ID | Propuesta | Estado |
|---|---|---|
| P-014 | Distribución local autónoma Template 0.1.0-draft.1, empaquetada a partir de revisión aprobada fija, con referencia local, inventario de huellas, versiones exactas y licencias; no fork ni sincronización. | Resuelta por D-024. |
| P-015 | Creación explícita de carpeta nueva con ID sintético, solo módulos seleccionados y compatibles, registros científicos vacíos, permisos declarados vacíos, acta de aprobación ficticia; guía de creación/exportación y verificador local; sin creación automática de repositorio ni Initializer. | Resuelta por D-025. |

P-014 compara un fork o dependencia de main, un paquete autocontenido y un servicio de inicialización. Se recomienda paquete autocontenido por D-002/D-005/D-008/D-016: pequeño coste en almacenamiento a cambio de autonomía y trazabilidad, sin mantenimiento de un servicio. Las huellas de un inventario confiable no son firmas. La referencia congelada no se convierte en autoridad de decisiones locales. P-015 evita incorporar registros ajenos a la nueva instancia y evita permisos implícitos. Se conservan el esquema Core y el contrato de módulo aprobados; la creación explícita no desarrolla la entrevista adaptativa de fase 7. Véanse [Template](../template/README.md) y [pruebas](TEMPLATE_TEST_REPORT.md). La configuración sintética no constituye una aprobación científica real ni autorización para datos reales, publicación o permisos. Los límites de fase 4/5 siguen vigentes. No iniciar fase 7 hasta nueva instrucción.

**D-024 (resuelve P-014; 2026-12-29):** el mantenedor aprueba la distribución autónoma y fijada de Template 0.1.0-draft.1, con referencia local, inventario de huellas y versiones; no fork ni sincronización automática. Se conserva la revisión ensayada y no se presume autenticación de la distribución.

**D-025 (resuelve P-015; 2026-12-29):** el mantenedor aprueba la creación explícita de instancias sintéticas nuevas, módulos seleccionados y compatibles, registros científicos y permisos declarados vacíos, aprobación ficticia, verificación y guía de exportación. No autoriza uso real, creación remota ni la entrevista adaptativa.

Evidencia de D-024/D-025: confirmación expresa del mantenedor de aprobación y pausa antes de la siguiente fase e instrucción de integración del [PR #6](https://github.com/arceander/Research-OS/pull/6). [Informe de pruebas](TEMPLATE_TEST_REPORT.md), 114/114 pruebas superadas en la revisión probada. Fase 6 cerrada en alcance sintético; fase 7 no iniciada hasta nueva instrucción. No se publica release.


## Fase 7 — decisiones aprobadas (2026-12-29)

| ID | Propuesta | Estado |
|---|---|---|
| P-016 | Aprobar [Initializer](../initializer/README.md) 0.1.0-draft.1 como protocolo conversacional portable y configuración declarativa; recomendación no equivale a selección, confirmación de dependencias, Core solo permitido. | Resuelta por D-026. |
| P-017 | Aprobar ejecución sintética local mediante Template existente: puerta de clasificación, capacidades como intención, permisos vacíos, borrador revisable y confirmación exacta vinculada a configuración/ruta, sin transferencia ni operaciones remotas. | Resuelta por D-027. |

Alternativas: formulario fijo (menor adaptación), skill con escritura directa de un proveedor (acoplamiento y riesgo), o diálogo portable más generación determinista (recomendado; revisión adicional a cambio de separación de responsabilidades). No introduce un proveedor, servicio de distribución ni cambios en el Core/Template aprobado. La configuración de revisión se conserva fuera de la instancia como snapshot; el manifiesto mantiene las autoridades locales. La confirmación de laboratorio no es autenticación, firma ni autorización real; futuros adaptadores de IA no deben confirmar en nombre del usuario. La clasificación de datos reales requiere los protocolos y pruebas pendientes.

Evidencia: [informe](INITIALIZER_TEST_REPORT.md), 19 nuevas + 114 regresiones; 133/133 superadas. Diálogo guiado y dos instancias locales verificadas. No se evaluó lenguaje libre con usuarios/modelos, controles reales de permisos ni conformidad. Revisión humana aprobada expresamente por el mantenedor; no iniciar fase 8 sin instrucción expresa.


**D-026 (resuelve P-016; 2026-12-29):** el mantenedor aprueba el contrato conversacional portable y la configuración declarativa de Initializer 0.1.0-draft.1, con recomendación separada de selección explícita, dependencias confirmadas y Core solo posible. Se conserva la revisión ensayada.

**D-027 (resuelve P-017; 2026-12-29):** el mantenedor aprueba la generación local sintética mediante Template existente, con puerta de clasificación, confirmación vinculada a configuración y destino, permisos vacíos y capacidades como intención. No autoriza datos reales, operaciones remotas, cambios de permisos ni release.

Evidencia de D-026/D-027: aprobación expresa del mantenedor ("valido, y no inicies la fase 8 hasta que te lo pida") y [PR #7](https://github.com/arceander/Research-OS/pull/7). Se cierra la fase 7 dentro del alcance sintético probado (133/133 pruebas registradas); la fase 8 permanece sin iniciar hasta nueva autorización expresa. Se mantienen los límites del informe y no se afirma conformidad global.


## Fase 8 — reinicio y decisiones expresas del mantenedor (2026-12-29)

La PR #8 queda **rechazada íntegramente** y cerrada sin integrar; la rama `phase-8-validation` y su cabecera `1638337e8ee97d24a24cbb5a231fabc1203f5ee9` se conservan como experimento. No se heredan sus decisiones, protocolos ni criterios. Nueva rama `phase-8-validation-rebuild` desde cierre de fase 7 `a296ab437268d29743802d3a4fb93f3eceb3c279`. Los IDs experimentales no se reintroducen como decisiones vigentes.

- **D-028 (concreta P-006, aprobada):** criterio V-11: exactitud de 100 % de hechos de referencia, sin invención ni carga ajena a la tarea; comparar archivos/bytes con lectura integral, tokens solo observables. V-12: tres personas no técnicas, tareas predefinidas y casos ficticios, sin ayuda crítica ni error de seguridad, registrar finalización, errores, tiempo y percepción; sin generalización. Aprobación expresa del mantenedor, 2026-12-29, después del registro de las medidas exploratorias, antes del retest sobre la distribución nueva y antes de evaluar personas/asistentes. P-006: criterios definidos; evidencia integral V-11/V-12 pendiente. No autoriza investigación con personas sin revisión apropiada.
- **D-029 (resuelve autorización F8-P01, aprobada para implementación candidata):** el mantenedor autoriza correcciones versionadas por fallos críticos de integridad longitudinal y verificación, conservando la revisión anterior y repitiendo exactamente los oráculos. Template/Initializer pasan a candidata `0.1.0-draft.2`; contratos Specification/Core/Module Profile sin cambio. No aprobar por ello la nueva fase, no integrar ni actualizar instancias existentes. Alternativas y límites en [informe](VALIDATION_REPORT.md). La revisión anterior permanece identificable y no autorizada para usos que dependan de controles no probados. Confirmación expresa del mantenedor, 2026-12-29.
- **D-030 (decisión operativa, aprobada):** preparar paquete y procedimiento reproducible para que el mantenedor ejecute el segundo entorno independiente. P-005 permanece abierto: no atribuir interoperabilidad, permisos reales o CAS remoto a simulaciones; no crear repositorio ni conceder acceso adicional sin autorización.
- **P-021 (pendiente):** alcance y diseño de evaluación de detección/minimización adicional (F8-03): conjunto sintético anotado de desarrollo/prueba separado, casos directos/indirectos, multilíngues, metadata y formatos, criterios de falsos negativos fijados previamente, revisión humana y bloqueo ante incertidumbre. No reescribir regex solo para satisfacer cuatro casos conocidos; no realizar desidentificación real ni editar el protocolo aprobado sin decisión humana. Riesgos y alternativas en informe. P-004 permanece abierto.

El [protocolo candidato](../validation/VALIDATION_PROTOCOL.md) y su runner quedaron fijados antes de ejecutar. Resultados: baseline 24/27, retest 26/27 (ambos repetidos); 143/143 regresiones y pruebas nuevas; V07c fallido. Próxima evidencia: [ensayo externo](../validation/external/README.md). Fase 8 candidata, **sin cierre ni integración**; fase 9 no iniciada.
