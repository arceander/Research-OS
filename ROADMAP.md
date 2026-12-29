# Research-OS — Hoja de ruta

**Actualizado:** 2026-12-29  
**Línea base:** Master Plan v0.1 aprobado.  
**Release del estándar:** ninguna.  
**Fase activa:** 2 — especificación, pendiente de ejecución.

La tabla es la vista operativa de la secuencia aprobada en [Master Plan §10](development/MASTER_PLAN.md#10-hoja-de-ruta-y-criterios-de-salida). El estado cambia cuando haya evidencia del trabajo realizado; los criterios de salida del plan no se rebajan unilateralmente.

| Fase | Entregable | Estado |
|---|---|---|
| 0. Planificación | Plan, decisiones y estructura documental | Completada |
| 1. Fundamentación | Análisis de soluciones y matriz comparativa | Completada y aprobada |
| 2. Especificación | Specification v0.1 | Siguiente |
| 3. Core | Core v0.1 | Pendiente |
| 4. Protocolos | Agent y Security Protocol | Pendiente |
| 5. Módulos | Contrato y seis módulos iniciales | Pendiente |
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

## Próximo incremento: Fase 2

- F2-01 — Definir alcance normativo, arquitectura lógica y glosario.
- F2-02 — Formalizar requisitos numerados y trazarlos a principios, decisiones, fundamentos y escenarios de validación.
- F2-03 — Definir contratos lógicos, autoridades, dependencias y reglas de versiones y compatibilidad.
- F2-04 — Definir perfiles/criterios de conformidad, evidencia y tratamiento de fallos críticos.
- F2-05 — Revisar coherencia y someter Specification v0.1 a revisión del mantenedor.

**Puerta de salida de fase 2:** Specification v0.1 revisada y trazable a necesidades; no comenzar el Core hasta su aprobación. Las rutas y esquemas físicos se detallarán en fase 3.

## Acuerdos y cuestiones

Consultar [DECISIONS.md](development/DECISIONS.md) para decisiones vigentes. La desidentificación asistida es un requisito de seguridad a estudiar, no una capacidad implementada. No existen todavía pruebas funcionales, módulos, skills ni automatizaciones.
