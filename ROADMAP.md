# Research-OS — Hoja de ruta

**Actualizado:** 2026-12-29  
**Línea base:** Master Plan v0.1 aprobado.  
**Release del estándar:** ninguna.  
**Fase en curso (rama candidata):** 8 — Validación integral; reinicio autorizado; pruebas externas y cobertura de identificación pendientes.

La tabla es la vista operativa de la secuencia aprobada en [Master Plan §10](development/MASTER_PLAN.md#10-hoja-de-ruta-y-criterios-de-salida). El estado cambia cuando haya evidencia del trabajo realizado; los criterios de salida del plan no se rebajan unilateralmente.

| Fase | Entregable | Estado |
|---|---|---|
| 0. Planificación | Plan, decisiones y estructura documental | Completada |
| 1. Fundamentación | Análisis de soluciones y matriz comparativa | Completada y aprobada |
| 2. Especificación | Specification v0.1 | Completada y aprobada |
| 3. Core | Core v0.1 | Completada y aprobada (prototipo sintético) |
| 4. Protocolos | Agent y Security Protocol | Completada y aprobada (alcance sintético) |
| 5. Módulos | Contrato y seis módulos iniciales | Completada y aprobada (alcance sintético) |
| 6. Template | Plantilla autónoma | Completada y aprobada (alcance sintético) |
| 7. Inicialización | Initializer adaptativo | Completada y aprobada (alcance sintético) |
| 8. Validación | Matriz de pruebas e informe | Candidata abierta (no aprobada) |
| 9. Consolidación | Primera release estable y traducción | Pendiente |
| 10. Pilotaje | Evaluación en investigaciones reales | Pendiente |

## Fase 1: fundamentación — completada

- F1-01 — Preguntas, categorías y criterios comparativos definidos ([Fundamentación §1](development/FOUNDATION.md#1-preguntas-alcance-y-método-f1-01)).
- F1-02 — Estándares y herramientas identificados con fuentes primarias y DOI cuando proceden.
- F1-03 — Matriz comparativa y alternativas arquitectónicas documentadas.
- F1-04 — Licencias comparadas y elección aprobada (D-015).
- F1-05 — 14 requisitos candidatos, alcance mínimo y enfoque de evaluación documentados; arquitectura y DSR aprobadas (D-016/D-017).

**Puerta de salida:** revisión comparativa documentada, supuestos y limitaciones explícitos, alcance mínimo y propuestas de requisitos suficientemente fundamentados. No iniciar la implementación del Core sin definir antes su contrato. No fijar fechas ni presuponer resultados de la revisión.

## Fase 2: especificación — completada

- F2-01 — Alcance normativo, arquitectura lógica y glosario definidos.
- F2-02 — 20 requisitos numerados trazados a principios, decisiones, fundamentos y escenarios de validación.
- F2-03 — Seis contratos lógicos del Core y reglas de extensión, dependencias, versiones y compatibilidad aprobadas.
- F2-04 — Criterios de conformidad, evidencia y tratamiento de fallos críticos aprobados.
- F2-05 — [Specification v0.1](specification/SPECIFICATION.md) aprobada (D-018).

**Puerta de salida de fase 2:** Specification v0.1 revisada y trazable a necesidades; no comenzar el Core hasta su aprobación. Las rutas y esquemas físicos se detallarán en fase 3.

## Fase 3: Core — completada

- F3-01 — Rutas, fuentes canónicas, formatos e identificadores del perfil sintético definidos ([Core](core/README.md)).
- F3-02 — Seis contratos materializados con JSON Schema y validador local de consistencia.
- F3-03 — [Instancia sintética](examples/core-synthetic/README.md) y recorrido humano/asistente preparados, sin servicio IA obligatorio.
- F3-04 — 26 pruebas locales superadas; medidas de archivos y bytes y límites documentados ([informe](development/CORE_TEST_REPORT.md)).
- F3-05 — Core v0.1 (0.1.0-draft.1) aprobado por el mantenedor (D-019).

**Puerta de salida de fase 3:** Core v0.1 funciona en un caso sintético simple y mantiene los contratos acordados. Los controles de seguridad y de agentes se diseñarán y probarán con mayor profundidad en fase 4; la conformidad global no puede declararse todavía.

## Fase 4: Protocolos — completada

- F4-01 — [Security Protocol](protocols/SECURITY_PROTOCOL.md) aprobado: clasificación por destino, mínimo privilegio y gobernanza, desidentificación, retención, incidentes y recuperación (D-020).
- F4-02 — [Agent Protocol](protocols/AGENT_PROTOCOL.md) aprobado: entrada, capacidades y permisos, aprobaciones, precedencia, concurrencia, traspaso y verificación (D-021).
- F4-03 — [Simulador local](tools/protocol_sim.py) de permisos, admisión, aprobación, concurrencia y preparación de marcadores ficticios; no control de acceso real.
- F4-04 — 36 pruebas nuevas y 26 de regresión superadas; CAS Git local y restauración aislada del Core, con cobertura y límites en [informe](development/PROTOCOL_TEST_REPORT.md).
- F4-05 — Protocolos aprobados por el mantenedor (D-020/D-021); no se ha probado autenticación/autorización efectiva remota ni interoperabilidad de IA.

**Puerta de salida de fase 4:** pruebas iniciales de permisos, seguridad y continuidad superadas; límites explícitos y revisión humana. No afirmar conformidad global.

## Fase 5: Módulos — completada

- F5-01 — [Contrato común y perfil](modules/README.md) aprobados (D-022); esquema portable, compatibilidad, autoridades, dependencias, versiones, permisos y ciclo de vida.
- F5-02 — Seis contratos iniciales y registros ficticios, independientes salvo Mixed Methods (Quantitative + Qualitative).
- F5-03 — Laboratorio local [ejecutable](examples/modules-synthetic/README.md): composición, recuperación selectiva y comprobación de transición; sin escrituras sobre instancias existentes.
- F5-04 — 39 pruebas nuevas + 62 regresiones superadas, [informe](development/MODULE_TEST_REPORT.md). No validación real de permisos, datos o metodología.
- F5-05 — P-012/P-013 aprobadas por el mantenedor (D-022/D-023).

**Puerta de salida:** módulos activables y combinables sin inconsistencias con Core en el laboratorio; pruebas y ejemplos disponibles y revisión humana aprobada. No habilitar investigaciones reales antes de las comprobaciones necesarias.

## Fase 6: Template — completada

- F6-01 — [Diseño de plantilla](template/README.md), D-024/D-025, versión 0.1.0-draft.1: distribución local congelada y estructura independiente.
- F6-02 — Empaquetador local `tools/template_pack.py`, sin sobreescritura, perfiles sintéticos y referencia con huellas; verificador autónomo y guías de entrada.
- F6-03 — Dos instancias generables (Core sin módulos y Mixed + Quantitative + Qualitative), instrucciones de creación, contexto, copia/exportación y restauración local.
- F6-04 — 13 pruebas nuevas y 101 regresiones superadas; [informe](development/TEMPLATE_TEST_REPORT.md). Sin autorización, permisos remotos ni validación integral.
- F6-05 — P-014/P-015 aprobadas expresamente por el mantenedor (D-024/D-025).

**Puerta de salida:** dos instancias sintéticas autónomas inicializables sin depender del contenido mutable central. Cumplida en laboratorio y aprobada por el mantenedor. No operaciones reales ni release.

## Fase 7: Initializer — completada

- F7-01 — [Contrato y alternativas](initializer/README.md): entrevista portable, configuración declarativa, ejecución mediante Template existente; P-016/P-017 aprobadas (D-026/D-027).
- F7-02 — [Protocolo de entrevista](initializer/INTERVIEW.md): preguntas adaptativas, clasificación previa, recomendaciones y selección explícita, revisión de capacidades/permisos, ejemplos narrativos ficticios.
- F7-03 — `tools/initializer.py`: diálogo guiado local, borrador JSON revisable, confirmación vinculada al contenido y destino, creación sintética y verificación por Template. Sin otorgamiento de permisos ni cambios de versiones.
- F7-04 — 19 pruebas nuevas + 114 regresiones superadas ([informe](development/INITIALIZER_TEST_REPORT.md)); dos perfiles generados y verificados, pruebas de bloqueo y alteración. No evaluación con personas ni varios LLM.
- F7-05 — Revisión humana y aprobación expresa de P-016/P-017 (D-026/D-027). El criterio técnico se demuestra de manera inicial con opciones de lenguaje natural guiadas y datos ficticios; no se declara interoperabilidad ni se inicia fase 8.

**Puerta de salida:** un usuario puede obtener una instancia funcional mediante lenguaje natural y aprobar su configuración. Evidencia local preliminar: diálogo guiado y confirmación exacta sintética; revisión del diseño aprobada por el mantenedor; evaluación de comprensión libre/usabilidad reservada para fase 8. No alterar el criterio del Master Plan.

## Fase 8: validación integral — candidata abierta

- F8-01 — PR #8 rechazada por el mantenedor y cerrada sin integración; rama histórica conservada. Reinicio desde revisión aprobada de fase 7.
- F8-02 — [Protocolo candidato](validation/VALIDATION_PROTOCOL.md) y pruebas fijados antes de ejecutar; trazabilidad a V-01–V-12, X-01–X-04 y RO-001–RO-020.
- F8-03 — Baseline: 133/133 regresiones; matriz local 24/27 repetida; dos fallos críticos y un fallo de cobertura. Correcciones de integridad longitudinal y frontera de verificación autorizadas por el mantenedor, versionadas en distribución candidata `0.1.0-draft.2`.
- F8-04 — Retest: 143/143 pruebas (10 nuevas), 26/27 subcasos locales en dos ejecuciones idénticas en observaciones; V07c sigue fallido. [Informe](development/VALIDATION_REPORT.md#8-actualización-vigente--correcciones-autorizadas-retest-de-draft2). No conformidad global.
- F8-05 — P-006 criterios de V-11/V-12 aprobados; [paquete externo](validation/external/README.md) preparado. Pendientes: nueva conversación, asistentes independientes y prueba humana, permisos remotos efectivos, cobertura de identificación, otras limitaciones del informe. No considerar evidencia pendiente como superada.

**Puerta de salida:** conservar resultados, correcciones y repetición, resolver fallos y completar evidencias según Master Plan/Specification; revisión expresa del mantenedor. No iniciar fase 9 ni publicar release, usar datos reales o integrar candidata hasta autorización.

## Próximo paso

Completar ensayo externo y decidir alcance de P-021 (evaluación de detección/minimización). Mantener versión anterior recuperable; no migración automática. Fase 8 no cerrada.

## Acuerdos y cuestiones

Consultar [DECISIONS.md](development/DECISIONS.md). Los prototipos son sintéticos: detección y preparación de marcadores ficticios, no desidentificación fiable; política declarativa y comprobaciones en laboratorio, no barrera de seguridad. Hay módulos aprobados en alcance sintético; existe Template aprobada en alcance sintético; existe Initializer local aprobado en alcance sintético; todavía no hay skills de producción, automatizaciones de producción, pruebas integrales de seguridad o interoperabilidad.
