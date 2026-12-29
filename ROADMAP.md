# Research-OS — Hoja de ruta

**Actualizado:** 2026-12-29  
**Línea base:** Master Plan v0.1 aprobado.  
**Release del estándar:** ninguna.  
**Próxima fase:** 6 — Template; pendiente de inicio por instrucción expresa del mantenedor.

La tabla es la vista operativa de la secuencia aprobada en [Master Plan §10](development/MASTER_PLAN.md#10-hoja-de-ruta-y-criterios-de-salida). El estado cambia cuando haya evidencia del trabajo realizado; los criterios de salida del plan no se rebajan unilateralmente.

| Fase | Entregable | Estado |
|---|---|---|
| 0. Planificación | Plan, decisiones y estructura documental | Completada |
| 1. Fundamentación | Análisis de soluciones y matriz comparativa | Completada y aprobada |
| 2. Especificación | Specification v0.1 | Completada y aprobada |
| 3. Core | Core v0.1 | Completada y aprobada (prototipo sintético) |
| 4. Protocolos | Agent y Security Protocol | Completada y aprobada (alcance sintético) |
| 5. Módulos | Contrato y seis módulos iniciales | Completada y aprobada (alcance sintético) |
| 6. Template | Plantilla autónoma | Siguiente; no iniciada |
| 7. Inicialización | Initializer adaptativo | Pendiente |
| 8. Validación | Matriz de pruebas e informe | Pendiente |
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

## Próximo paso: fase 6 (no iniciada)

El mantenedor aprobó P-012/P-013 y pidió detener el desarrollo antes de fase 6. Al recibir nueva instrucción, recuperar contexto mediante AGENTS.md, ROADMAP.md, decisiones vigentes y Master Plan §10; consultar los contratos Core, protocolos y Modules. La fase 6 empaquetará una estructura replicable con versión fijada, instrucciones de creación/exportación y dos instancias sintéticas autónomas inicializables sin depender del contenido mutable central. Validar decisiones de diseño antes de integrar; no iniciar Initializer ni operaciones reales.

## Acuerdos y cuestiones

Consultar [DECISIONS.md](development/DECISIONS.md). Los prototipos son sintéticos: detección y preparación de marcadores ficticios, no desidentificación fiable; política declarativa y comprobaciones en laboratorio, no barrera de seguridad. Hay módulos aprobados en alcance sintético; todavía no hay Initializer, Template, skills de producción, automatizaciones de producción, pruebas integrales de seguridad o interoperabilidad.
