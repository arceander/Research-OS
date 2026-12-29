# Research-OS — Hoja de ruta

**Actualizado:** 2026-12-29  
**Línea base:** Master Plan v0.1 aprobado.  
**Release del estándar:** ninguna.  
**Próxima fase:** 5 — Módulos; pendiente de inicio por instrucción expresa del mantenedor.

La tabla es la vista operativa de la secuencia aprobada en [Master Plan §10](development/MASTER_PLAN.md#10-hoja-de-ruta-y-criterios-de-salida). El estado cambia cuando haya evidencia del trabajo realizado; los criterios de salida del plan no se rebajan unilateralmente.

| Fase | Entregable | Estado |
|---|---|---|
| 0. Planificación | Plan, decisiones y estructura documental | Completada |
| 1. Fundamentación | Análisis de soluciones y matriz comparativa | Completada y aprobada |
| 2. Especificación | Specification v0.1 | Completada y aprobada |
| 3. Core | Core v0.1 | Completada y aprobada (prototipo sintético) |
| 4. Protocolos | Agent y Security Protocol | Completada y aprobada (alcance sintético) |
| 5. Módulos | Contrato y seis módulos iniciales | Siguiente; no iniciada |
| 6. Template | Plantilla autónoma | Pendiente |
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

## Próximo paso: fase 5 (no iniciada)

El mantenedor aprobó ambos protocolos y solicitó una pausa antes de la fase 5, que retomará en una nueva conversación. Al recibir su instrucción de continuar, leer AGENTS.md, ROADMAP.md, decisiones vigentes y los contratos de extensión y dependencias de Specification §6, además de la sección pertinente del Master Plan. La fase 5 tiene por objeto el contrato común y los seis módulos iniciales previstos (literatura, diseño, cuantitativo, cualitativo, mixto y publicación). Esta anotación recupera el alcance ya aprobado, no inicia su diseño o implementación. No habilitar investigaciones reales ni automatizar permisos hasta comprobación efectiva de la infraestructura; completar pruebas integrales en fase 8.

## Acuerdos y cuestiones

Consultar [DECISIONS.md](development/DECISIONS.md). Los prototipos son sintéticos: detección y preparación de marcadores ficticios, no desidentificación fiable; política declarativa y comprobaciones en laboratorio, no barrera de seguridad. Todavía no hay módulos, skills, automatizaciones de producción, pruebas integrales de seguridad o interoperabilidad.
